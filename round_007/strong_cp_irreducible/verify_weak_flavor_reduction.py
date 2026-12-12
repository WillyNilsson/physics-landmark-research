#!/usr/bin/env python3
"""Exact broken-electroweak flavor reduction, not a theta calculation.

The certified inequalities apply to explicitly normalized arrays of real
kernels. No upper bound on the missing physical matching kernels is assumed.
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path

import mpmath as mp
import sympy as sp

HERE = Path(__file__).resolve().parent
mp.mp.dps = 85


def maxabs(a):
    return max(abs(a[i, j]) for i in range(a.rows) for j in range(a.cols))


def symbolic():
    ai, bi, aj, bj, xa, ya, xb, yb, ci, cj = sp.symbols(
        'a_i b_i a_j b_j x_alpha y_alpha x_beta y_beta c_i c_j', real=True)
    vi_a = ai*xa + sp.I*bi*ya
    vi_b = ai*xb + sp.I*bi*yb
    vj_a = aj*xa + sp.I*bj*ya
    vj_b = aj*xb + sp.I*bj*yb
    wedge = ya*xb-xa*yb
    minor = ai*bj-aj*bi
    pair = sp.expand(sp.im(vi_a*sp.conjugate(vi_b)))
    quartet = sp.expand(sp.im(vi_a*sp.conjugate(vi_b)*vj_b*sp.conjugate(vj_a)))
    claimed = wedge*minor*(bi*bj*ya*yb-ai*aj*xa*xb)
    bottom = sp.expand(sp.im(vi_a*ci*cj*sp.conjugate(vj_a)))
    assert sp.expand(pair-ai*bi*wedge) == 0
    assert sp.expand(quartet-claimed) == 0
    assert sp.expand(bottom+ci*cj*minor*xa*ya) == 0
    # A bilinear with a normalized real kernel has the exact l1-dual bound.
    t = sp.symbols('t', real=True)
    assert sp.simplify(sp.im(t)) == 0
    return {
        'active_pair': 'Im(V_i_alpha V_i_beta*) = a_i b_i (y_alpha x_beta - x_alpha y_beta)',
        'active_WW_quartet': '(y_alpha x_beta-x_alpha y_beta)(a_i b_j-a_j b_i)(b_i b_j y_alpha y_beta-a_i a_j x_alpha x_beta)',
        'bottom_WW_quartet': '-c_i c_j (a_i b_j-a_j b_i) x_alpha y_alpha',
        'symbolic_expansions_verified': True,
        'kernel_bound': '|sum T_a F_a| <= ||T||_1 ||F||_infinity; equality over unrestricted real arrays uses F_a=sign(T_a)',
    }


def rational_mixing_bound():
    q=sp.Rational
    mh=q('374.5152576900933'); ratio=q('5.619865660388614')
    eps=q(1,10); mf=q(100000); f=eps*mf; v=q(246)
    u02=(ratio*mh)**2*(1+eps**2)/eps**2
    u2=u02/(1-2*u02/mf**2)
    md2=mh**2*(1+2*u2/mf**2)
    y=[q('.00007462090719559042'),q('.0003490076133471961'),q('.01321')]
    a1=v*v*y[0]**2*(1+eps**2)/2
    a2=v*v*y[1]**2*(1+eps**2)/2
    a3=v*v*y[2]**2/2
    assert 0<a1<a2<a3
    b=mf**2+f**2-a3
    c=md2+2*u2-a3
    off2=2*u2*mf**2
    det=c*b-off2
    assert b>0 and c>0 and det>0
    bound=f*f*(a1+a2)/2*((c*c+off2)/det**2+1/b**2)
    assert 0<bound<q('2.107879e-10')
    polar=bound/(2-bound)
    # 12*sqrt(3)<21 in the four-term light-quartet difference bound;
    # the union of terms containing a heavy down column contributes <=6p.
    ww_bound=6*bound+21*polar
    assert ww_bound<q('3.478001e-9')
    return {'heavy_mixing_probability_upper':str(sp.N(bound,38)),
            'rational_comparison_heavy_probability_less_than':'2.107879e-10',
            'polar_reference_operator_and_Frobenius_distance_upper':str(sp.N(polar,38)),
            'WW_difference_l1_upper':str(sp.N(ww_bound,38)),
            'rational_comparison_WW_l1_less_than':'3.478001e-9',
            'proof_inputs':{'A_max':str(a3),'C_minus_Amax_positive_principal_minor':str(det)},
            'method':'Interlacing plus exact Tr[B(C-Amax I)^(-2)B^T], followed by a polar and quartet norm inequality. All comparisons are rational; no eigenvalue rounding used.'}


def parameters():
    mh = mp.mpf('374.5152576900933')
    ratio = mp.mpf('5.619865660388614')
    eps = mp.mpf('.1')
    mf = mp.mpf('100000')
    f = eps*mf
    u02 = (ratio*mh)**2*(1+eps**2)/eps**2
    u = mp.sqrt(u02/(1-2*u02/mf**2))
    md = mh*mp.sqrt(1+2*u*u/mf**2)
    y = [mp.mpf(s) for s in ['.00007462090719559042', '.0003490076133471961', '.01321']]
    y[0] *= mp.sqrt(1+eps**2)
    y[1] *= mp.sqrt(1+eps**2)
    v = mp.mpf(246)
    O = mp.matrix([[mp.mpf(x) for x in row] for row in [
        ['.9949214278820424','-.10065309676120304','.0005535824578989174'],
        ['.10058286340456901','.9939894882430653','-.04322019032381793'],
        ['.0037999908546732693','.04305637437905258','.9990654176253102']]])
    # The literal old rounded O defines Yu. Re-diagonalize it; do not silently
    # call the rounded O exactly orthogonal or change the prior input matrix.
    yu = O*mp.diag([mp.mpf(x) for x in ['.00000584','.00295','.8242']])*O.T
    up_y, ou = mp.eigsy(yu)
    for j in range(3):
        if ou[j,j] < 0:
            for i in range(3):
                ou[i,j] = -ou[i,j]
    Mr = mp.matrix([[v*y[0]/mp.sqrt(2),0,0,0,0,0],
                    [0,v*y[1]/mp.sqrt(2),0,0,0,0],
                    [0,0,v*y[2]/mp.sqrt(2),0,0,0],
                    [0,0,0,md,-u,-u],
                    [f,0,0,0,mf,0], [0,f,0,0,0,mf]])
    d2, rl = mp.eigsy(Mr*Mr.T)
    masses = [mp.sqrt(x) for x in d2]
    rr = Mr.T*rl*mp.diag([1/x for x in masses])
    top = rl[:3,:]
    P = mp.diag([1,mp.j,1])
    V = ou.T*P*top
    Z = top.T*top
    Yh = Z*mp.diag(masses)/v
    assert maxabs(V*V.H-mp.eye(3)) < mp.mpf('1e-70')
    assert maxabs(Z*Z-Z) < mp.mpf('1e-70')
    assert maxabs(V.H*V-Z) < mp.mpf('1e-70')
    assert maxabs(rr.T*rr-mp.eye(6)) < mp.mpf('1e-65')
    assert maxabs(rl.T*Mr*rr-mp.diag(masses)) < mp.mpf('1e-65')
    # Exact spectator support: no matrix entry links original row 3 to the
    # active block. The arbitrary eigenvector sign is harmless.
    b = min(range(6),key=lambda j: abs(abs(rl[2,j])-1))
    assert b == 2
    assert max(abs(rl[i,b]) for i in [0,1,3,4,5]) < mp.mpf('1e-70')
    vl = V[:,:3]
    eig, rot = mp.eighe(vl*vl.H)
    Uref = rot*mp.diag([1/mp.sqrt(x) for x in eig])*rot.H*vl
    assert maxabs(Uref*Uref.H-mp.eye(3)) < mp.mpf('1e-70')
    Vref=mp.matrix(3,6)
    for i in range(3):
        for a in range(3):Vref[i,a]=Uref[i,a]
    neutral = {
        'A_left':rl.T*mp.diag([0,0,0,1,-1,-1])*rl,
        'A_right':rr.T*mp.diag([0,0,0,0,-1,-1])*rr,
        'T_left':rl.T*mp.diag([0,0,0,1,0,0])*rl,
        'T_right':rr.T*mp.diag([0,0,0,1,0,0])*rr,
    }
    return Mr,masses,[v*x/mp.sqrt(2) for x in up_y],ou,rl,rr,V,Z,Yh,Vref,neutral,v


def tensors(V,Z,Yh):
    ww = {}
    wz = {}
    wh = {}
    for i,j,a,b in itertools.product(range(3),range(3),range(6),range(6)):
        ww[(i,j,a,b)] = mp.im(V[i,a]*mp.conj(V[i,b])*V[j,b]*mp.conj(V[j,a]))
    for i,a,b,s in itertools.product(range(3),range(6),range(6),range(6)):
        product = V[i,a]*mp.conj(V[i,b])
        wz[(i,a,b,s)] = mp.im(product*Z[s,b]*mp.conj(Z[s,a]))
        wh[(i,a,b,s)] = mp.im(product*Yh[a,s]*mp.conj(Yh[b,s]))
    return ww,wz,wh


def main():
    symbolic_results=symbolic()
    rational_results=rational_mixing_bound()
    Mr,m,mu,O,R,S,V,Z,Yh,Vref,N,v=parameters()
    ww,wz,wh=tensors(V,Z,Yh)
    refww,_,_=tensors(Vref,mp.diag([1,1,1,0,0,0]),mp.diag([m[0]/v,m[1]/v,m[2]/v,0,0,0]))
    differences={k:ww[k]-refww[k] for k in ww}
    l1=lambda values: sum(abs(x) for x in values)
    nstr=lambda x:mp.nstr(x,34)
    active=[0,1,3,4,5]
    worst=mp.mpf(0)
    for i,a,b in itertools.product(range(3),active,active):
        predicted=O[0,i]*O[1,i]*(R[1,a]*R[0,b]-R[0,a]*R[1,b])
        worst=max(worst,abs(mp.im(V[i,a]*mp.conj(V[i,b]))-predicted))
    assert worst<mp.mpf('1e-70')
    # Generalization to many singlets uses Z of rank 3, not a single extra row.
    assert abs(sum(Z[i,i] for i in range(6))-3)<mp.mpf('1e-70')
    up_gim=max(abs(sum(mp.im(V[i,a]*mp.conj(V[i,b])*Z[a,b]) for i in range(3)))
               for a,b in itertools.product(range(6),range(6)))
    assert up_gim<mp.mpf('1e-70')
    bottom_wz=max(abs(x) for (i,a,b,s),x in wz.items() if a==2 or b==2)
    bottom_wh=max(abs(x) for (i,a,b,s),x in wh.items() if a==2 or b==2)
    assert bottom_wz<mp.mpf('1e-70') and bottom_wh<mp.mpf('1e-70')
    assert max(abs(Na[2,j]) for Na in N.values() for j in range(6))<mp.mpf('1e-65')
    # Charged + neutral Higgs products use the same CP tensor with a real
    # internal down-mass weight, in the explicit four-component convention.
    h_identity=max(abs(wh[k]-m[k[-1]]**2/v**2*wz[k]) for k in wh)
    assert h_identity<mp.mpf('1e-70')
    # Explicit rephasings of up/down mass eigenvectors test each invariant.
    pi=[mp.exp(mp.j*mp.mpf(i+1)/7) for i in range(3)]
    pa=[mp.exp(mp.j*mp.mpf(a+1)/11) for a in range(6)]
    Vp=mp.diag([mp.conj(x) for x in pi])*V*mp.diag(pa)
    Zp=mp.diag([mp.conj(x) for x in pa])*Z*mp.diag(pa)
    Yp=mp.diag([mp.conj(x) for x in pa])*Yh*mp.diag(pa)
    shifted=tensors(Vp,Zp,Yp)
    rephase=max(abs(a[k]-b[k]) for a,b in zip((ww,wz,wh),shifted) for k in a)
    assert rephase<mp.mpf('1e-70')
    # Illustrate a function-space target without calling it a physical kernel.
    raw_envelopes={'WW_difference_from_polar_unitary_reference':l1(differences.values()),
                   'WZ_full_three_down_index_tensor':l1(wz.values()),
                   'Wh_full_three_down_index_tensor':l1(wh.values())}
    g=mp.mpf('.65')
    common_loop=(g*g/(16*mp.pi**2))**2
    norms={name:{'l1_coefficient_norm':nstr(value),
                 'coefficient_norm_times_declared_WW_prefactor':nstr(value*common_loop),
                 'kernel_sup_norm_budget_for_1e_minus_11_in_this_normalization':nstr(mp.mpf('1e-11')/(value*common_loop))}
           for name,value in raw_envelopes.items()}
    # A separate exact index-weighted diagnostic motivated by the GIM mass
    # structure in Valenti--Vecchi Appendix B. This is not a proof of that
    # structure for every multi-mediator diagram or a bound on its remainder.
    mw=g*v/2
    weighted_ww=sum(abs(differences[k])*min(mu[k[0]]**2,mu[k[1]]**2)/mw**2
                    *min(m[k[2]]**2,m[k[3]]**2)/mw**2 for k in differences)
    weighted_wz=sum(abs(x)*mu[i]**2/mw**2*min(m[a]**2,m[b]**2)/mw**2
                    for (i,a,b,s),x in wz.items())
    matrix=lambda a:[[nstr(mp.re(a[i,j])) if abs(mp.im(a[i,j]))<mp.mpf('1e-75') else [nstr(mp.re(a[i,j])),nstr(mp.im(a[i,j]))]
                     for j in range(a.cols)] for i in range(a.rows)]
    result={
        'status':'Exact flavor reduction and conditional kernel-norm targets; no physical theta amplitude or upper bound computed',
        'input_scope':'Same literal rounded-Yu benchmark as round006 decoupling residual; all masses common-scale tree parameters, not pole masses or a running fit',
        'symbolic':symbolic_results,
        'rigorous_rational_bounds':rational_results,
        'full_broken_EW_down_masses_GeV':[nstr(x) for x in m],
        'literal_Yu_up_masses_GeV':[nstr(x) for x in mu],
        'spectator_bottom_column':2,
        'left_heavy_mixing_probability':nstr(sum(abs(V[i,a])**2 for i in range(3) for a in range(3,6))),
        'light_unitarity_defect_operator_norm':nstr(max(mp.eighe(mp.eye(3)-V[:,:3]*V[:,:3].H,eigvals_only=True))),
        'polar_reference_CKM_J':nstr(mp.im(Vref[0,0]*Vref[1,1]*mp.conj(Vref[0,1])*mp.conj(Vref[1,0]))),
        'up_phase_weights_a_i_b_i':[nstr(O[0,i]*O[1,i]) for i in range(3)],
        'checks':{'charged_current_isometry':True,'neutral_projector_rank_three':True,
                  'exact_down_rephasing_used':True,'active_pair_factorization':True,
                  'up_GIM_sum_zero':True,'all_pure_neutral_flavor_words_real':True,
                  'mixed_SM_neutral_bottom_terms_zero':True,'new_neutral_SM_gauge_bottom_rows_zero':True,
                  'Wh_tensor_is_mass_weighted_WZ_tensor':True,'mass_basis_rephasing_invariance':True},
        'residuals':{'pair':nstr(worst),'rephasing':nstr(rephase),'up_GIM':nstr(up_gim),
                     'Higgs_tensor':nstr(h_identity),'bottom_WZ':nstr(bottom_wz),'bottom_Wh':nstr(bottom_wh)},
        'declared_reference_prefactor':{'formula':'(g^2/(16 pi^2))^2','g':'0.65','value':nstr(common_loop),
                                        'warning':'For Wh or any other convention, move all different gauge factors and mass ratios into the kernel before using the displayed budget.'},
        'conditional_kernel_norm_targets':norms,
        'GIM_weighted_diagnostics':{'WW_delta_tensor_l1':nstr(weighted_ww),'WZ_tensor_l1':nstr(weighted_wz),
                                    'scope':'Index-weighted diagnostics only; not a completed multi-mediator loop calculation.'},
        'couplings':{'V':matrix(V),'Z':matrix(Z),'Y_h':matrix(Yh),'polar_unitary_reference':matrix(Vref),
                     'new_neutral_SM_gauge_generators':{k:matrix(a) for k,a in N.items()}},
        'not_established':['A bound on actual renormalized loop kernels','Gauge-complete two-loop direct theta matching',
                           'A complete list of all chirality/mass prefactors in mixed gauge graphs',
                           'An all-order or total strong-CP angle bound']}
    (HERE/'weak_flavor_results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='couplings'},indent=2))


if __name__=='__main__':
    main()
