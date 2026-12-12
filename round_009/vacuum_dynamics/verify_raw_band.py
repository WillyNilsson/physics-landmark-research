#!/usr/bin/env python3
"""Unsubtracted finite scalar/volume model: all-time band-separation bound.

The proof uses minmax, a separated Sylvester equation, and equal-rank projection
angles. Floating-point matrix comparisons are regressions, while the analytic
gap and coupling bounds are retained as exact rationals. No continuum or
zero-volume-limit theorem is asserted.
"""
from pathlib import Path
from fractions import Fraction as Q
import json, math
import numpy as np
import scipy.linalg as la

checks=[]
def check(name,passed,detail=None):
    row={'name':name,'passed':bool(passed)}
    if detail is not None:row['detail']=detail
    checks.append(row)
    if not passed:raise AssertionError(name)

def upper_sqrt(q,scale=10**12):
    """Exact rational upper bound obtained by integer arithmetic."""
    n=q.numerator*scale*scale
    d=q.denominator
    j=math.isqrt(n//d)
    if j*j*d<n:j+=1
    ans=Q(j,scale)
    assert ans*ans>=q
    assert (ans-Q(1,scale))**2<q
    return ans

# Independent dense construction of the raw, even-parity regulator.
nv,nf=40,10
lo,hi,alpha=Q(2,5),Q(9,5),Q(1,100)
h=(hi-lo)/(nv+1)
v=float(lo)+float(h)*np.arange(1,nv+1)
N=nv*nf
D=np.zeros((nf,nf))
for j in range(1,nf):
    n=2*j
    D[j-1,j]=math.sqrt(n*(n-1))/2
    D[j,j-1]=-D[j-1,j]
W=Q(nf*(2*nf-1),2)
G=-2*float(alpha/h**2)*np.eye(N)
links=[]
for j in range(nv-1):
    t=.5*math.log(v[j+1]/v[j])
    link=la.expm(t*D)
    links.append(link)
    sl=slice(j*nf,(j+1)*nf);sr=slice((j+1)*nf,(j+2)*nf)
    G[sl,sr]=float(alpha/h**2)*link
    G[sr,sl]=float(alpha/h**2)*link.T
for j in range(nv):
    G[j*nf+nf-1,j*nf+nf-1]-=float(alpha*W)/(4*v[j]**2)
Kdiag=((2*np.arange(nf)[None,:]+.5)/v[:,None]).ravel()
Pidx=np.arange(nv)*nf
Qidx=np.array([j for j in range(N) if j%nf])
P=np.zeros((N,N));P[Pidx,Pidx]=1
Gcross=G[np.ix_(Qidx,Pidx)]
k_actual=float(la.svdvals(Gcross)[0])
g=4*alpha/h**2+alpha*W/(4*lo**2)
ksq=alpha**2/(2*h**2*lo**2)
ku=upper_sqrt(ksq)
delta=Q(5,2)/hi-Q(1,2)/lo
check('even_parity_band_geometry_condition',delta>0 and hi<5*lo)
check('exact_delta_5_over_36',delta==Q(5,36))
check('exact_G_bound_112239_over_3136',g==Q(112239,3136))
check('exact_cross_coupling_squared_1681_over_6272',ksq==Q(1681,6272))
check('rational_square_root_upper',ku*ku>=ksq)
check('antisymmetric_dilation_generator',la.norm(D+D.T)==0.)
check('ground_dilation_norm',abs(la.norm(D[:,0])**2-.5)<1e-14)
check('unitary_matrix_links',max(la.norm(x.T@x-np.eye(nf)) for x in links)<1e-12)
g_eigen=la.eigvalsh(G)
check('negative_geometric_remainder',g_eigen[-1]<0.)
check('norm_G_under_exact_bound',max(abs(g_eigen))<float(g))
check('cross_coupling_under_exact_bound',k_actual*k_actual<float(ksq))
# The upper link bound is an independent consequence of the integral identity
# (e^(tD)-I)|0> = int_0^t e^(sD) D|0> ds.
link_max=max(la.norm((x-np.eye(nf))[:,0]) for x in links)
check('ground_link_integral_bound',link_max<=float(h/(2*lo))/math.sqrt(2)+1e-14)

slow=np.sin(math.pi*(v-float(lo))/float(hi-lo))*np.exp(-(v-1.05)**2/(2*.16**2))
slow/=la.norm(slow)
initial=np.zeros(N,complex);initial[Pidx]=slow
rows=[]
for mass in (280,400,800):
    mq=Q(mass)
    gap=mq*delta-g
    check('strict_raw_band_gap_'+str(mass),gap>0)
    a=mq/(2*lo)
    c=Q(5,2)*mq/hi-g
    check('gap_matches_band_endpoints_'+str(mass),c-a==gap)
    H=G+mass*np.diag(Kdiag)
    A=H[np.ix_(Pidx,Pidx)]
    C=H[np.ix_(Qidx,Qidx)]
    B=H[np.ix_(Qidx,Pidx)]
    ae,au=la.eigh(A)
    ce=la.eigvalsh(C)
    he,hu=la.eigh(H)
    check('ground_compression_upper_'+str(mass),ae[-1]<=float(a)+1e-11)
    check('excited_compression_lower_'+str(mass),ce[0]>=float(c)-1e-11)
    check('minmax_low_spectrum_'+str(mass),he[nv-1]<=ae[-1]+1e-10)
    check('minmax_high_spectrum_'+str(mass),he[nv]>=ce[0]-1e-10)
    low_count=int(np.sum(he<float((a+c)/2)))
    check('low_spectral_projection_rank_'+str(mass),low_count==nv)
    V=hu[:,:nv]
    X=V[Qidx,:]
    Y=V[Pidx,:]
    Pi=V@V.T
    angle=float(la.svdvals(X)[0])
    projection_distance=float(max(abs(la.eigvalsh(P-Pi))))
    check('equal_rank_principal_angle_identity_'+str(mass),abs(projection_distance-angle)<2e-12)
    sylvester=C@X-X*he[:nv][None,:]+B@Y
    sylvester_res=float(la.norm(sylvester,2))
    check('exact_low_subspace_Sylvester_equation_'+str(mass),sylvester_res<2e-10)
    observed_compression_gap=float(ce[0]-ae[-1])
    check('Sylvester_actual_gap_bound_'+str(mass),angle<=k_actual/observed_compression_gap+2e-12)
    check('Sylvester_exact_rational_gap_bound_'+str(mass),angle*angle<=float(ksq/gap**2)+2e-12)
    prob_upper=min(Q(1),4*ksq/gap**2)
    times=[]
    for tq in (Q(2,25),Q(7,10),Q(2)):
        t=float(tq)
        # All input vectors in the P subspace are covered by this operator norm.
        UP=hu@(np.exp(-1j*he*t)[:,None]*hu[Pidx,:].T)
        QUP=UP[Qidx,:]
        op_transition=float(la.svdvals(QUP)[0])
        check('operator_transition_bound_'+str(mass)+'_'+str(tq),op_transition**2<=float(prob_upper)+2e-11)
        evolved=UP@slow
        compressed=au@(np.exp(-1j*ae*t)*(au.T@slow))
        lifted=np.zeros(N,complex);lifted[Pidx]=compressed
        err=float(la.norm(evolved-lifted))
        state_upper=min(Q(2),2*ku*(1+tq*ku)/gap)
        check('raw_projected_state_bound_'+str(mass)+'_'+str(tq),err<=float(state_upper)+2e-11)
        check('raw_evolution_normalized_'+str(mass)+'_'+str(tq),abs(np.vdot(evolved,evolved).real-1)<2e-12)
        leak=float(np.sum(abs(evolved[Qidx])**2))
        if mass==400 and tq==Q(2,25):
            check('independent_raw_evolution_matches_prior_verifier',abs(leak-1.892753986876272e-8)<2e-12)
        times.append({'T_exact':str(tq),'T':t,'operator_transition_probability':op_transition**2,'packet_excited_probability':leak,'packet_state_error_vs_raw_compression':err,'state_error_upper_exact':str(state_upper),'state_error_upper':float(state_upper)})
    rows.append({'mass':mass,'ground_band_upper_exact':str(a),'excited_band_lower_exact':str(c),'gap_lower_exact':str(gap),'gap_lower':float(gap),'observed_compression_gap':observed_compression_gap,'low_subspace_rank':low_count,'principal_angle_sine':angle,'projection_distance':projection_distance,'Sylvester_residual':sylvester_res,'all_time_probability_upper_exact':str(prob_upper),'all_time_probability_upper':float(prob_upper),'times':times})

out={'status':'passed','check_count':len(checks),'checks':checks,'raw_band_results':rows,
 'regulator':{'geometry_points':nv,'even_fast_levels':nf,'volume_min_exact':str(lo),'volume_max_exact':str(hi),'alpha_exact':str(alpha),'geometry_spacing_exact':str(h),'raw_matter_H':'m(N+1/2)/v; no ground-energy subtraction','G_norm_upper_exact':str(g),'cross_coupling_squared_upper_exact':str(ksq),'cross_coupling_upper_rational':str(ku),'cross_coupling_observed_norm':k_actual,'delta_exact':str(delta),'mass_threshold_for_positive_certified_gap_exact':str(g/delta)},
 'theorem':{'assumptions':'Finite Hermitian block H=[A B*;B C], spectra A<=a<c<=C, ||B||<=k, initial normalized vector in P.','spectral_projection':'Minmax gives rank(P) eigenvalues <=a and the rest >=c. Sylvester integral implies ||Q Pi_low||<=k/(c-a). Equal ranks imply ||P-Pi_low||=||Q Pi_low||.','all_time_transition_probability':'||Q exp(-itH)P||^2 <= min(1,4k^2/(c-a)^2)','state_error':'||exp(-itH)psi0-exp(-itA)psi0|| <= min(2,2k(1+|t|k)/(c-a))','raw_mode_gap':'d=m(5/(2 v_max)-1/(2 v_min))-g > 0.','raw_coupling_bound':'k^2 <= alpha^2/(2 h^2 v_min^2).'},
 'numerics':'Exact rational formulas certify the analytic bounds for the ideal matrices defined by unitary links. Floating-point diagonalizations, exponentials and spectral-projector comparisons are numerical regressions, not directed-rounding certificates.',
 'scope':'Actual unsubtracted finite even-parity homogeneous-scalar/volume model. The geometric band condition v_max<5v_min and sufficiently large m are essential for this sufficient bound. The gap estimate fails as h->0 at fixed mass; no continuum or boundary-state-selection theorem is inferred.',
 'not_claimed':['Complete scalar-field ultraviolet renormalization','Uniform continuum adiabatic theorem','Physical initial-state or boundary-scale selection','PC109 solved']}
Path(__file__).with_name('raw_band_results.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(out,indent=2,sort_keys=True))
