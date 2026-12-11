#!/usr/bin/env python3
"""A CKM fit and conditional EFT quality window, using common-scale inputs.

No unknown loop coefficient is asserted to be computed or bounded here.
The optional discrete spurion construction is Murai--Nakayama's existing idea.
"""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np
from scipy.linalg import null_space

OUT = Path(__file__).resolve().parent
LP = 16*np.pi**2


def ckm_standard(t12, t23, t13, delta):
    s12, s23, s13 = np.sin([t12, t23, t13])
    c12, c23, c13 = np.cos([t12, t23, t13])
    z = s13*np.exp(1j*delta)
    return np.array([[c12*c13, s12*c13, z.conjugate()],
        [-s12*c23-c12*s23*z, c12*c23-s12*s23*z, s23*c13],
        [s12*s23-c12*c23*z, -c12*s23-s12*c23*z, c23*c13]])


def jarlskog(v):
    return float(np.imag(v[0,0]*v[1,1]*v[0,1].conjugate()*v[1,0].conjugate()))


def aligned_decomposition(v):
    """Construct real O and imaginary 12 rotation Ud with |O^T Ud|=|V|.

    This construction is numerical at the supplied physical point. It is not
    asserted to parametrize every possible unitary matrix.
    """
    last = np.abs(v[:,2]); q = null_space(last.reshape(1,3)).T
    theta = .5*np.arcsin(2*jarlskog(v)/np.prod(last))
    co, si = np.cos(theta), np.sin(theta)
    x = (abs(v[0,0])**2-si*si*(1-last[0]**2))/(co*co-si*si)
    phase = np.arctan2(q[1,0], q[0,0])
    offset = np.arccos(np.sqrt(x/(1-last[0]**2)))
    candidates=[]
    for phi in [phase+offset, phase-offset, phase+offset+np.pi, phase-offset+np.pi]:
        rot = np.array([[np.cos(phi), np.sin(phi)],[-np.sin(phi), np.cos(phi)]])
        orth = np.vstack([rot@q,last])
        ud = np.array([[co,-1j*si,0],[-1j*si,co,0],[0,0,1]])
        actual = orth.T@ud
        if jarlskog(actual)<0:
            ud=ud.conjugate();actual=actual.conjugate()
        error=float(np.max(abs(abs(actual)-abs(v))))
        candidates.append((error,orth,ud,theta))
    return min(candidates,key=lambda x:x[0])


def spurion_sum(eps, charge, order=4):
    """Sum eps^(p+q), p,q>=0, p-q=charge mod order; nonzero charge."""
    return (eps**charge+eps**(order-charge))/((1-eps**2)*(1-eps**order))


def main():
    # Antusch--Hinze--Saad arXiv:2510.01312v2 Table 2, MSbar, 3 TeV,
    # PDG-2024 input column. All six Yukawas and four CKM inputs share a scale.
    yu=np.array([5.84e-6,2.95e-3,.8242])
    yd=np.array([1.28e-5,2.54e-4,.01321])
    target=ckm_standard(.22705,.04307,.00380,1.139)
    fit_error,orth,ud,theta=aligned_decomposition(target)
    assert fit_error<2e-14
    hu=orth@np.diag(yu*yu)@orth.T
    hd=ud@np.diag(yd*yd)@ud.conj().T
    q=abs(hd[0,1])/np.sqrt(hd[0,0].real*hd[1,1].real)
    tau=q/(1+q);r=np.sqrt(q/(1-q))
    ybare=np.sqrt(np.diag(hd).real/np.array([1-tau,1-tau,1]))
    y0=np.diag(ybare)
    bsign=-np.sign(hd[0,1].imag)
    brow=r*np.array([1,1j*bsign,0])
    w=brow.conj()/np.sqrt(1+2*r*r)
    hd_matched=y0@(np.eye(3)-np.outer(w,w.conj()))@y0
    assert np.linalg.norm(hd-hd_matched)<1e-18
    cc=y0@hu@y0
    heavy_y=y0@w
    invariant=float(np.imag(heavy_y.conj()@(hd@hu-hu@hd)@heavy_y))
    invariant_formula=-2*bsign*r*r/(1+2*r*r)*(ybare[0]**2-ybare[1]**2)*cc[0,1]
    assert abs(invariant-invariant_formula)<1e-31

    # Exact down-sector generalized-CP check. All physical scalar fluctuations
    # are even under CP' = ordinary CP times S2 reflection and flavor parity.
    p=np.diag([1.,-1.,1.,1.])
    mheavy=3000.;mhat=mheavy/np.sqrt(1+2*r*r);vh=174.
    mass=np.zeros((4,4),dtype=complex);mass[:3,:3]=vh*y0
    mass[3,:3]=mhat*brow;mass[3,3]=mhat
    f0=np.zeros_like(mass);f0[:3,:3]=y0
    f1=np.zeros_like(mass);f1[3,0]=1
    f2=np.zeros_like(mass);f2[3,1]=1j*bsign
    cp_errors=[float(np.linalg.norm(p@x.conj()@p-x)) for x in [mass,f0,f1,f2]]
    assert max(cp_errors)<1e-15
    ul,sv,_=np.linalg.svd(mass);order=np.argsort(sv);sv=sv[order];ul=ul[:,order]
    full_v=orth.T@ul[:3,:3]
    full_v_error=float(np.max(abs(abs(full_v)-abs(target))))
    full_mass_error=float(np.max(abs(sv[:3]/(vh*yd)-1)))
    assert full_v_error<1e-7 and full_mass_error<1e-7

    # The known approximate Z4 spurion selection rule, n=k=1.
    # Exact NB Z2: S,D odd. Z4_app: S=DL=2, DR=Q=d=u=X=1, H=0.
    charges={"S":2,"DL":2,"DR":1,"Q":1,"d":1,"u":1,"X":1,"H":0}
    raw={"mass":-charges["DL"]+charges["DR"],
         "lower":charges["S"]-charges["DL"]+charges["d"],
         "upper":charges["S"]-charges["Q"]+charges["H"]+charges["DR"],
         "S2_mass":2*charges["S"]-charges["DL"]+charges["DR"]}
    assert {k:v%4 for k,v in raw.items()}=={"mass":3,"lower":1,"upper":2,"S2_mass":3}
    eps=1e-4;cutoff=2.4e18;u=r*mhat/eps
    s1=spurion_sum(eps,1);s2=spurion_sum(eps,2)
    # Independently enumerate the charge sums. Includes both X^2 and X*^2.
    for charge,closed in [(1,s1),(2,s2)]:
        finite=sum(eps**(a+b) for a in range(10) for b in range(10) if (a-b-charge)%4==0)
        assert abs(finite-closed)<1e-18
    # Coefficient convention: each real-scalar-basis dimension-five mass
    # monomial has |c|<=1; each upper-block flavor vector has Euclidean norm<=1.
    mass_imag=s1*u*u/(mhat*cutoff)
    upper_imag=s2*r*u/cutoff*(1/ybare[0]+1/ybare[1])
    real_bound=2*mass_imag+upper_imag+s1*vh*vh/(mhat*cutoff)
    phase_bound=float(np.arctan((mass_imag+upper_imag)/(1-real_bound)))
    plain_upper=r*r*mhat/(eps*cutoff)*(1/ybare[0]+1/ybare[1])
    q6=(u/cutoff)**2
    dim6_yukawa_bound=q6*(np.sum(1/ybare)+np.sum(1/yu))
    tradeoff_a=r*r*mhat/cutoff
    tradeoff_b=2*tradeoff_a*(1/ybare[0]+1/ybare[1])
    tradeoff_epsilon=np.sqrt(tradeoff_a/tradeoff_b)

    # Check the exact Schur complement rather than linearizing the phase.
    rng=np.random.default_rng(20261212);max_phase=0.;max_det_error=0.
    for _ in range(2000):
        k1=rng.normal(size=3);k1/=np.linalg.norm(k1)
        k2=rng.normal(size=3);k2/=np.linalg.norm(k2)
        e=vh*s2*u/cutoff*(k1+1j*k2)
        cr=rng.uniform(-2,2);ci=rng.uniform(-1,1)
        dm=s1*u*u/cutoff*(cr+1j*ci)
        schur=mhat+dm-mhat*brow@np.linalg.solve(vh*y0,e)
        angle=float(np.angle(schur))
        assert abs(angle)<=phase_bound*(1+1e-10)
        max_phase=max(max_phase,abs(angle))
        pert=mass.copy();pert[:3,3]=e;pert[3,3]+=dm
        direct=np.angle(np.linalg.det(pert))
        max_det_error=max(max_det_error,abs(direct-angle))
    assert max_det_error<1e-13

    # Explicit reference estimates, distinguished from upper bounds.
    lam_s=.1;portal=1e-10;ms=np.sqrt(2*lam_s)*u
    log=np.log(ms/mheavy);t=log/LP
    c12=float(cc[0,1]);overlap_leading=-3*bsign*eps**2*c12*t*t
    scalar_ll_envelope=eps**2*portal/(8*np.pi**2*lam_s)*log
    # Valenti--Vecchi eqs (26),(28), with their numerical scaling estimates.
    analytic_generic=6e-18*r*r
    mb=vh*yd[2]
    logmass=np.log(mheavy*mheavy/(mb*mb))
    nonanalytic_generic=5e-17*(1000/mheavy)**2*r*r*logmass**3
    result={
      "status":"common-scale CKM/mass fit and conditional EFT window; unknown mixed thresholds not certified",
      "input_source":"https://arxiv.org/html/2510.01312v2 (Table 2, MSbar, 3 TeV, PDG-2024 inputs)",
      "input_yu":yu.tolist(),"input_yd":yd.tolist(),
      "input_angles_radians":[.22705,.04307,.00380,1.139],
      "target_J":jarlskog(target),"target_abs_CKM":abs(target).tolist(),
      "theta_complex_12":float(theta),"real_up_Hu":hu.tolist(),"real_up_O":orth.tolist(),
      "bare_Yd_diagonal":ybare.tolist(),"r_each_B_component_over_Mhat":float(r),
      "B_imaginary_sign":float(bsign),"CKM_modulus_fit_max_error":fit_error,
      "C12":c12,"C_squared_12":float((cc@cc)[0,1]),
      "irreducible_analytic_CP_invariant":invariant,
      "irreducible_analytic_theta_per_unknown_coefficient":invariant/LP**3,
      "down_sector_CP_errors_mass_and_three_yukawas":cp_errors,
      "full_4x4_CKM_modulus_max_error":full_v_error,
      "full_4x4_light_mass_relative_error":full_mass_error,
      "full_4x4_unitarity_defect_norm":float(np.linalg.norm(full_v.conj().T@full_v-np.eye(3))),
      "discrete_charges":charges,"operator_raw_charges_mod4":{k:v%4 for k,v in raw.items()},
      "epsilon":eps,"cutoff_GeV":cutoff,"heavy_mass_GeV":mheavy,"bare_Mhat_GeV":float(mhat),
      "scalar_vev_each_GeV":float(u),"scalar_mass_benchmark_GeV":float(ms),
      "scalar_quartic":lam_s,"portal":portal,
      "dim5_S1S2_heavy_mass_phase_bound":float(mass_imag),
      "dim5_upper_block_phase_bound":float(upper_imag),
      "all_dim5_block_phase_bound_including_real_denominator":phase_bound,
      "plain_Z2_upper_block_phase_bound_without_spurion_suppression":float(plain_upper),
      "generic_dim6_quark_yukawa_trace_bound":float(dim6_yukawa_bound),
      "direct_GdualG_dim6_scale":float(q6),
      "small_epsilon_dim5_tradeoff_A_over_epsilon_plus_B_epsilon":{"A":float(tradeoff_a),"B":float(tradeoff_b),"epsilon_minimizing_only_quality":float(tradeoff_epsilon),"quality_minimum_only":float(2*np.sqrt(tradeoff_a*tradeoff_b))},
      "Wilson_coefficient_sample_max_phase":max_phase,"Schur_vs_full_det_max_error":max_det_error,
      "SM_Yukawa_only_overlap_leading_double_log":float(overlap_leading),
      "known_scalar_leading_log_norm_envelope_if_alignment_discarded":float(scalar_ll_envelope),
      "Valenti_Vecchi_generic_analytic_order_estimate":float(analytic_generic),
      "Valenti_Vecchi_generic_decoupling_order_estimate_with_log_cubed":float(nonanalytic_generic),
      "uncomputed":["complete mixed up-quark/heavy-scalar finite thresholds","full RG transport from CP scale with all new fields","gauged/anomaly-free or renormalizable UV realization of approximate discrete spurion","full flavor/collider likelihood and cosmological history"],
    }
    (OUT/"window_results.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))


if __name__=="__main__": main()
