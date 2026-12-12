#!/usr/bin/env python3
"""Finite-volume-interval, finite-level coupled geometry/matter evolution.

This is a declared regulator model of the homogeneous scalar mode, with its
static ground energy subtracted to isolate dynamical dressing. It is not a
renormalization claim about a complete field or a continuum gravity completion.
"""
from pathlib import Path
from fractions import Fraction as Q
import json, math
import numpy as np
import scipy.linalg as la
import scipy.sparse as sparse
from scipy.sparse.linalg import expm_multiply

checks=[]
def check(name,passed,detail=None):
    row={'name':name,'passed':bool(passed)}
    if detail is not None:row['detail']=detail
    checks.append(row)
    if not passed:raise AssertionError(name)


def model(nv=40,nfast=10,alpha=.01,lo=.4,hi=1.8):
    step=(hi-lo)/(nv+1);v=lo+step*np.arange(1,nv+1)
    D=np.zeros((nfast,nfast))
    for j in range(1,nfast):
        n=2*j;D[j-1,j]=math.sqrt(n*(n-1))/2;D[j,j-1]=-D[j-1,j]
    links=[la.expm(D/2*math.log(v[j+1]/v[j])) for j in range(nv-1)]
    block=[[None for _ in range(nv)] for _ in range(nv)]
    edge_weight=nfast*(2*nfast-1)/2
    for j in range(nv):
        diag=-2*alpha/step**2*np.eye(nfast)
        # P D^2 P - (PDP)^2 corrects the highest-level Galerkin edge.
        diag[-1,-1]-=alpha*edge_weight/(4*v[j]**2)
        block[j][j]=sparse.csr_matrix(diag)
        if j+1<nv:
            block[j][j+1]=sparse.csr_matrix(alpha/step**2*links[j])
            block[j+1][j]=sparse.csr_matrix(alpha/step**2*links[j].T)
    G=sparse.bmat(block,format='csr')
    kval=(2*np.arange(nfast)[None,:]/v[:,None]).ravel()
    K=sparse.diags(kval,format='csr')
    # The exact scalar-wave packet belongs to the declared finite regulator.
    slow=np.sin(math.pi*(v-lo)/(hi-lo))*np.exp(-(v-1.05)**2/(2*.16**2))
    slow=slow/la.norm(slow)
    init=np.zeros((nv,nfast),complex);init[:,0]=slow;init=init.ravel()
    Pidx=np.arange(nv)*nfast
    PHP=G[Pidx,:][:,Pidx].toarray()
    naive=alpha/step**2*(np.diag(-2*np.ones(nv))+np.diag(np.ones(nv-1),1)+np.diag(np.ones(nv-1),-1))
    geometric=naive-np.diag(alpha/(8*v*v))
    unitarity=max(la.norm(U.T@U-np.eye(nfast)) for U in links)
    # Rational, conservative bound; covariant Dirichlet Laplacian is unitarily
    # equivalent to the free one and has norm below 4 alpha/h^2.
    hq=(Q(str(hi))-Q(str(lo)))/(nv+1);aq=Q(str(alpha));lq=Q(str(lo));hiq=Q(str(hi))
    wq=Q(nfast*(2*nfast-1),2)
    gbound=4*aq/hq**2+aq*wq/(4*lq*lq)
    gap=2/hiq  # even sector; actual first excited energy is 2/v >= 2/hi
    return v,step,G,K,init,slow,Pidx,PHP,naive,geometric,gbound,gap,unitarity

rows=[]
for mass in (5.,20.,80.,400.):
    v,step,G,K,init,slow,Pidx,PHP,naive,geometric,gq,dq,unitarity=model()
    tf=.08;H=G+mass*K
    out=expm_multiply(-1j*tf*H,init)
    check('coupled_H_hermitian_'+str(mass),sparse.linalg.norm(H-H.getH())<1e-12)
    check('unitary_links_'+str(mass),unitarity<1e-12)
    check('coupled_norm_'+str(mass),abs(np.vdot(out,out).real-1)<2e-11)
    projected=out[Pidx]
    leakage=float(max(0.,1-np.vdot(projected,projected).real))
    def small_evolve(A):
        es,us=la.eigh(A);return us@(np.exp(-1j*es*tf)*(us.T@slow))
    bo=small_evolve(PHP);na=small_evolve(naive);ge=small_evolve(geometric)
    lift=lambda pp:np.asarray([pp[j] if ell==0 else 0 for j in range(len(v)) for ell in range(10)],complex)
    exact_error=float(la.norm(out-lift(bo)))
    naive_error=float(la.norm(out-lift(na)))
    geometric_error=float(la.norm(out-lift(ge)))
    # Pure-state trace distance is invariant under an overall phase. The norm
    # comparisons above test the actual Hamiltonian convention and include it.
    def trace_distance(pp):
        return math.sqrt(max(0.,1-abs(np.vdot(out,lift(pp)))**2))
    trace_bo=trace_distance(bo);trace_naive=trace_distance(na);trace_geom=trace_distance(ge)
    amp_bound=2*gq/(Q(str(mass))*dq)
    leak_bound=min(Q(1),amp_bound*amp_bound)
    state_bound=min(Q(2),(1+Q(str(tf))*gq)*amp_bound)
    check('all_time_gap_bound_'+str(mass),leakage<=float(leak_bound)+2e-11)
    check('finite_time_BO_bound_'+str(mass),exact_error<=float(state_bound)+2e-11)
    ev=float(np.vdot(out,H@out).real);ev0=float(np.vdot(init,H@init).real)
    check('coupled_energy_conservation_'+str(mass),abs(ev-ev0)<2e-9)
    # Positive Hilbert norm permits the usual trace over the fast sector.
    state=out.reshape(len(v),10);rho=state@state.conj().T
    purity=float(np.trace(rho@rho).real)
    check('trace_distance_bounded_by_vector_error_'+str(mass),trace_bo<=exact_error+2e-8)
    rows.append({'mass':mass,'T':tf,'geometry_grid':len(v),'even_fast_levels':10,'excited_fast_probability':leakage,'all_time_probability_upper_exact':str(leak_bound),'all_time_probability_upper':float(leak_bound),'full_state_error_vs_exact_compressed_H':exact_error,'finite_time_state_error_upper':float(state_bound),'full_state_error_vs_static_only_H':naive_error,'full_state_error_vs_continuum_Born_Huang_H':geometric_error,'pure_state_trace_distance_vs_compressed_H':trace_bo,'pure_state_trace_distance_vs_static_only_H':trace_naive,'pure_state_trace_distance_vs_Born_Huang_H':trace_geom,'geometry_purity':purity,'norm_error':float(abs(np.vdot(out,out).real-1)),'energy_error':abs(ev-ev0),'G_norm_upper_exact':str(gq),'K_gap_lower_exact':str(dq)})
check('heavy_mass_reduces_excitation_in_samples',rows[-1]['excited_fast_probability']<rows[0]['excited_fast_probability']/30)
check('Born_Huang_improves_high_mass_comparison',rows[-1]['full_state_error_vs_continuum_Born_Huang_H']<rows[-1]['full_state_error_vs_static_only_H'])

# Independent constant-shift computation includes all fast excitations.
v,step,G,K,init,slow,Pidx,PHP,naive,geom,gq,dq,uu=model(nv=28,nfast=8)
H=G+20*K;tf=.08;B=17.
y0=expm_multiply(-1j*tf*H,init)
yB=expm_multiply(-1j*tf*(H+B*sparse.eye(H.shape[0])),init)
phase=float(la.norm(yB-np.exp(-1j*B*tf)*y0))
check('constant_shift_with_entanglement',phase<2e-11)

# Also evolve the literal, unsubtracted homogeneous-mode Hamiltonian. This
# avoids mistaking the preceding calibration for an allowed local field
# counterterm. Here its v-dependent ground energy is retained in both full
# and compressed evolution; the all-time KP=0 theorem does not apply to it.
raw=[]
for mass in (5.,20.,80.,400.):
    v,step,G,K,init,slow,Pidx,PHP,naive,geom,gq,dq,uu=model()
    Ezero=sparse.diags(np.repeat(mass/(2*v),10),format='csr')
    H=G+mass*K+Ezero;tf=.08
    out=expm_multiply(-1j*tf*H,init)
    er,ur=la.eigh(PHP+np.diag(mass/(2*v)))
    bo=ur@(np.exp(-1j*er*tf)*(ur.T@slow))
    lifted=np.zeros((len(v),10),complex);lifted[:,0]=bo;lifted=lifted.ravel()
    leak=float(max(0.,1-np.sum(abs(out[Pidx])**2)))
    err=float(la.norm(out-lifted))
    dist=math.sqrt(max(0.,1-abs(np.vdot(out,lifted))**2))
    raw.append({'mass':mass,'T':tf,'excited_fast_probability':leak,'full_state_error_vs_unsubtracted_compressed_H':err,'pure_state_trace_distance_vs_unsubtracted_compressed_H':dist,'volume_expectation':float(np.sum(np.repeat(v,10)*abs(out)**2))})
    check('unsubtracted_coupled_norm_'+str(mass),abs(np.vdot(out,out).real-1)<2e-11)
    check('unsubtracted_coupled_energy_'+str(mass),abs(np.vdot(out,H@out).real-np.vdot(init,H@init).real)<2e-8)
raw_shift=expm_multiply(-1j*tf*(H+17*sparse.eye(H.shape[0])),init)
raw_phase=float(la.norm(raw_shift-np.exp(-17j*tf)*out))
check('unsubtracted_constant_shift_with_entanglement',raw_phase<2e-11)

# Regulator comparisons are numerical convergence checks, not a proof of an
# infinite-level or zero-volume-boundary limit.
conv=[]
for nv,nf in ((40,6),(40,10),(40,14),(80,10)):
    v,step,G,K,init,slow,Pidx,PHP,naive,geom,gq,dq,uu=model(nv=nv,nfast=nf)
    out=expm_multiply(-.08j*(G+80*K),init).reshape(nv,nf)
    leakage=float(max(0.,1-np.sum(abs(out[:,0])**2)))
    F=v/(1+v);expect=float(np.sum(F[:,None]*abs(out)**2))
    conv.append({'geometry_grid':nv,'even_fast_levels':nf,'excited_probability':leakage,'expectation_v_over_1_plus_v':expect})
check('fast_cutoff_convergence',abs(conv[1]['expectation_v_over_1_plus_v']-conv[2]['expectation_v_over_1_plus_v'])<1e-9)
check('geometry_grid_comparison',abs(conv[1]['expectation_v_over_1_plus_v']-conv[3]['expectation_v_over_1_plus_v'])<2e-4)

out={'status':'passed','check_count':len(checks),'checks':checks,'coupled_evolutions':rows,'constant_shift_phase_residual':phase,'unsubtracted_coupled_evolutions':raw,'unsubtracted_constant_shift_phase_residual':raw_phase,'regulator_comparisons':conv,
 'model':'v in [.4,1.8], Dirichlet geometry grid; finite even oscillator levels, exact matrix links for instantaneous-basis dilation; highest-level Galerkin correction retained; instantaneous mode ground energy is explicitly subtracted to isolate dynamics; no complete-field renormalization is inferred.',
 'unsubtracted_model':'The same finite differential approximation, retaining m/(2v) in the full and compressed Hamiltonians. Exact evolution and constant-shift identity are tested; the KP=0 all-time bound is not asserted for this model.',
 'theorem':{'assumptions':'H=mK+G self-adjoint finite matrix; KP=0, K>=d Q, ||G||<=g; initial state normalized in P.', 'all_time_excitation_probability':'||Q exp(-iHt)psi0||^2 <= min(1,4g^2/(m^2 d^2))','projected_evolution_error':'||exp(-iHt)psi0-exp(-iPGPt)psi0|| <= min(2,2g(1+|t|g)/(m d))','proof':'Conserve ||Hpsi(t)||=||Gpsi0||<=g. Then m||Kpsi(t)||<=2g, so ||Qpsi(t)||<=2g/(md). Integrate the projected equation by Duhamel and add its Q component.','regulator_limit':'g grows as alpha/h^2 and the boundary/gap controls change as v_min tends to zero. This finite theorem is not a uniform continuum adiabatic theorem.'},
 'not_claimed':['Zero-volume self-adjoint extension selected','Continuum-field ultraviolet completion','Dynamic small-curvature state selection','Independent acceptance of PC109']}
Path(__file__).with_name('coupled_evolution_results.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(out,indent=2,sort_keys=True))
