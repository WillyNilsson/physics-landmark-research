#!/usr/bin/env python3
"""Exact anomaly/selection/determinant checks and high-precision tree matching.

This verifies a renormalizable tree embedding, not radiative strong-CP safety.
All anomaly sums use left-handed Weyl fermions and physical hypercharges.
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path

import mpmath as mp
import sympy as sp

HERE = Path(__file__).resolve().parent
Q = sp.Rational


def anomaly_checks():
    # name, color dimension, weak dimension, color-cubic sign, Y, A, T, copies
    rows = [
        ("Q", 3, 2, 1, Q(1, 6), 1, 0, 3),
        ("uc", 3, 1, -1, Q(-2, 3), -1, 0, 3),
        ("dc", 3, 1, -1, Q(1, 3), -1, 0, 3),
        ("L", 1, 2, 0, Q(-1, 2), -3, 0, 3),
        ("ec", 1, 1, 0, 1, 3, 0, 3),
        ("nc", 1, 1, 0, 0, 3, 0, 3),
        ("DL", 3, 1, 1, Q(-1, 3), 2, 1, 1),
        ("DRc", 3, 1, -1, Q(1, 3), -1, -1, 1),
        ("EL", 3, 1, 1, Q(1, 3), -2, -1, 1),
        ("ERc", 3, 1, -1, Q(-1, 3), 1, 1, 1),
        ("FL", 3, 1, 1, Q(-1, 3), 0, 0, 2),
        ("FRc", 3, 1, -1, Q(1, 3), 0, 0, 2),
    ]
    anomalies = {}
    for j, lab in enumerate(["Y", "A", "T"]):
        anomalies[f"gravity^2_{lab}"] = sum(c*w*n*r[4+j] for r in rows for _,c,w,_,_,_,_,n in [r])
        anomalies[f"SU3^2_{lab}"] = sum(w*n*r[4+j] for r in rows for _,c,w,_,_,_,_,n in [r] if c == 3)
        anomalies[f"SU2^2_{lab}"] = sum(c*n*r[4+j] for r in rows for _,c,w,_,_,_,_,n in [r] if w == 2)
    for inds in itertools.combinations_with_replacement(range(3), 3):
        name = "_".join("YAT"[i] for i in inds)
        anomalies[name] = sum(c*w*n*sp.prod(r[4+i] for i in inds) for r in rows for _,c,w,_,_,_,_,n in [r])
    anomalies["SU3^3"] = sum(w*n*s for _,c,w,s,y,a,t,n in rows)
    assert all(sp.simplify(v) == 0 for v in anomalies.values()), anomalies
    weak_doublets = sum(c*n for _,c,w,s,y,a,t,n in rows if w == 2)
    assert weak_doublets % 2 == 0
    # Generalized-CP reflection: one full SM family, plus both chiralities
    # of one messenger. Include u_R and the leptons, not just down fields.
    reflected = [r for r in rows if r[0] in {"Q","uc","dc","L","ec","nc","FL","FRc"}]
    reflection = {
        "SU3_instanton_sign_exponent":sum(r[2] for r in reflected if r[1]==3),
        "SU2_instanton_sign_exponent":sum(r[1] for r in reflected if r[2]==2),
        "Weyl_component_count":sum(r[1]*r[2] for r in reflected),
    }
    for i,j in itertools.combinations_with_replacement(range(3),2):
        scales=[6,1,1]
        reflection["integer_charge_square_"+"YAT"[i]+"YAT"[j]]=sum(
            r[1]*r[2]*(scales[i]*r[4+i])*(scales[j]*r[4+j]) for r in reflected)
    assert all(v % 2 == 0 for v in reflection.values())
    # One-loop abelian kinetic-mixing beta traces, including complex scalars.
    scalars = [(2, Q(1,2), 0, 0), (1,0,1,0), (1,0,4,2), (2,0,2,1)]
    mixing = {}
    for i,j in [(0,1),(0,2),(1,2)]:
        f = sum(c*w*n*r[4+i]*r[4+j] for r in rows for _,c,w,_,_,_,_,n in [r])
        s = sum(r[0]*r[1+i]*r[1+j] for r in scalars)
        mixing["YAT"[i]+"YAT"[j]] = str(sp.simplify(Q(2,3)*f + Q(1,3)*s))
    return {"continuous_anomalies": {k: str(v) for k,v in anomalies.items()},
            "weak_doublets": weak_doublets, "kinetic_mixing_beta_traces": mixing,
            "generalized_CP_reflection_even_parity_checks":{k:int(v) for k,v in reflection.items()}}


def selection_checks():
    # Four-component fermion charges. All listed singlets are SM-neutral scalars.
    f = {"d":(1,0), "DL":(2,1), "DR":(1,1), "FL":(0,0), "FR":(0,0)}
    scalar = {"X":(1,0), "Xc":(-1,0), "chi":(4,2), "chic":(-4,-2),
              "eta1":(2,1), "eta1c":(-2,-1), "eta2":(2,1), "eta2c":(-2,-1)}
    yukawas = {}
    for left in ["DL", "FL"]:
        for right in ["d", "DR", "FR"]:
            q = tuple(f[right][i]-f[left][i] for i in range(2))
            allowed = ["bare"] if q == (0,0) else []
            allowed += [s for s,v in scalar.items() if tuple(q[i]+v[i] for i in range(2)) == (0,0)]
            yukawas[left+"_"+right] = allowed
    assert yukawas == {"DL_d":[], "DL_DR":["X"], "DL_FR":["eta1","eta2"],
                        "FL_d":["Xc"], "FL_DR":[], "FL_FR":["bare"]}
    # The SM Higgs is neutral under A,T. Test Q H d_R-like operators.
    higgs = {}
    for right in ["d","DR","FR"]:
        q=(f[right][0]-1,f[right][1])
        higgs[right] = q == (0,0)
    assert higgs == {"d":True,"DR":False,"FR":False}

    # All scalar monomials up to degree four that can multiply DD or Q H D.
    # This is an exact finite enumeration, not an all-dimension quality bound.
    allowed_operators = {}
    names = list(scalar)
    for bilinear, charge, max_degree in [("barDL_DR",(-1,0),4),("barQ_H_DR",(0,1),4),
                                          ("barQ_H_FR",(-1,0),2)]:
        levels={}
        for degree in range(max_degree+1):
            found=[]
            for inds in itertools.combinations_with_replacement(range(len(names)), degree):
                ch=tuple(charge[k]+sum(scalar[names[i]][k] for i in inds) for k in range(2))
                if ch==(0,0): found.append("*".join(names[i] for i in inds) or "1")
            levels[str(degree)]=found
        allowed_operators[bilinear]=levels
    assert allowed_operators["barDL_DR"]["1"] == ["X"]
    assert not allowed_operators["barDL_DR"]["2"]
    assert not any(allowed_operators["barQ_H_DR"][str(i)] for i in range(3))
    assert set(allowed_operators["barQ_H_DR"]["3"]) == {"X*X*eta1c","X*X*eta2c"}
    return {"renormalizable_singlet_yukawas":yukawas,"SM_Higgs_yukawas_allowed":higgs,
            "finite_operator_enumeration":allowed_operators}


def scalar_checks():
    # Positive sum-of-squares potential; a rational witness avoids conditioning.
    a,b,c,d,e,f,g,h = z = sp.symbols("a b c d e f g h", real=True)
    X,chi,eta1,eta2 = a+sp.I*b,c+sp.I*d,e+sp.I*f,g+sp.I*h
    abs2=lambda x: sp.expand(x*sp.conjugate(x))
    fx,w,u=Q(3),Q(5),Q(2)
    beta=u*u/w
    V=(abs2(X)-fx**2)**2+(abs2(chi)-w**2)**2
    V+=(abs2(eta1)-u**2)**2+(abs2(eta2)-u**2)**2
    V+=abs2(eta1**2-beta*chi)+abs2(eta2**2+beta*chi)
    point={a:fx,b:0,c:w,d:0,e:u,f:0,g:0,h:-u}
    assert sp.expand(V).subs(point)==0
    assert all(sp.diff(V,x).subs(point)==0 for x in z)
    H=sp.hessian(V,z).subs(point)
    ev=H.eigenvals()
    assert H.rank()==6
    assert ev[0]==2 and all(v.is_positive for v in ev if v != 0)
    # Gauge tangent vectors i q phi at the vacuum.
    A=sp.Matrix([0,fx,0,4*w,0,2*u,2*u,0])
    T=sp.Matrix([0,0,0,2*w,0,u,u,0])
    assert H*A == sp.zeros(8,1) and H*T == sp.zeros(8,1)
    assert sp.Matrix.hstack(A,T).rank()==2
    return {"potential_at_vacuum":"0", "hessian_rank":int(H.rank()),
            "hessian_eigenvalues":{str(k):int(v) for k,v in ev.items()},
            "two_zero_modes_are_gauge":True,
            "CP_odd_Im_eta1c_eta2":str(sp.im(sp.conjugate(eta1)*eta2).subs(point))}


def determinant_check():
    m=sp.Matrix(3,3,sp.symbols("m0:9"))
    G=sp.Matrix(1,2,sp.symbols("g0:2"))
    H=sp.Matrix(2,3,sp.symbols("h0:6"))
    F=sp.Matrix(2,2,sp.symbols("f0:4"))
    md=sp.Symbol("mD")
    full=sp.zeros(6)
    full[:3,:3]=m; full[3,3]=md; full[3,4:6]=G
    full[4:6,:3]=H; full[4:6,4:6]=F
    delta=sp.expand(full.det()-md*m.det()*F.det())
    assert delta==0
    return {"symbolic_block_identity":str(delta),
            "colored_determinant":"det(m) * det(M_F) * lambda_D * lambda_E * abs(X)^2",
            "assumption":"real positive determinant factors, CP sets bare theta=0 branch"}


def numerical_matching():
    mp.mp.dps=90
    # Copied numerical inputs from round_003/strong_cp/window_results.json.
    conv=lambda x:mp.mpf(str(x))
    yd=[conv(x) for x in [7.462090719559042e-5,3.490076133471961e-4,0.01321]]
    O=mp.matrix([[conv(x) for x in r] for r in [
        [0.9949214278820424,-0.10065309676120304,0.0005535824578989174],
        [0.10058286340456901,0.9939894882430653,-0.04322019032381793],
        [0.0037999908546732693,0.04305637437905258,0.9990654176253102]]])
    M=conv(374.5152576900933); r=conv(5.619865660388614)
    eps=mp.mpf("1e-4"); MF=mp.mpf("1e10"); xv=eps*MF
    desired=r*M; w=desired*mp.sqrt(1+eps**2)/eps
    u=w/mp.sqrt(1-2*w*w/MF**2)
    KD=1+2*u*u/MF**2; Kd=1+eps**2
    ld=M*mp.sqrt(KD)/xv
    # Consistent Higgs normalization with previous benchmark.
    vh=mp.mpf(246)/mp.sqrt(2)
    full=mp.matrix(6)
    effective=mp.matrix(4)
    for i in range(3):
        full[i,i]=vh*yd[i]*(mp.sqrt(Kd) if i<2 else 1)
        effective[i,i]=vh*yd[i]
    full[3,3]=ld*xv; full[3,4]=-u;full[3,5]=mp.j*u
    full[4,0]=xv;full[5,1]=xv; full[4,4]=MF;full[5,5]=MF
    effective[3,0]=desired;effective[3,1]=-mp.j*desired;effective[3,3]=M
    reflect=mp.diag([1,-1,1,1,1,-1])
    cp_error=mp.norm(reflect*full.conjugate()*reflect-full)
    assert cp_error==0
    B=mp.matrix([[eps*u/mp.sqrt(KD*Kd),-mp.j*eps*u/mp.sqrt(KD*Kd),0]])
    match_error=max(abs(B[0,0]-desired),abs(B[0,1]+mp.j*desired),abs(ld*xv/mp.sqrt(KD)-M))
    ev,U=mp.eighe(full*full.H); ev4,U4=mp.eighe(effective*effective.H)
    V=O.T*U[:3,:3]; V4=O.T*U4[:3,:3]
    mass_error=max(abs(mp.sqrt(ev[i]/ev4[i])-1) for i in range(3))
    ckm_error=max(abs(abs(V[i,j])-abs(V4[i,j])) for i in range(3) for j in range(3))
    J=mp.im(V[0,0]*V[1,1]*mp.conj(V[0,1])*mp.conj(V[1,0]))
    # Gauge-invariant full colored determinant includes the exotic E mass.
    det=mp.det(full)*xv
    expected=mp.fprod(full[i,i] for i in range(3))*ld*xv**2*MF**2
    det_error=abs(det/expected-1)
    assert match_error<mp.mpf("1e-75")
    assert mass_error<mp.mpf("1e-12") and ckm_error<mp.mpf("1e-12")
    assert det_error<mp.mpf("1e-75") and abs(mp.arg(det))<mp.mpf("1e-75")
    return {"MF_GeV":float(MF),"chi_vev_GeV":float(MF),"X_vev_GeV":float(xv),
            "eta_vev_each_GeV":float(u),"epsilon":float(eps),"lambda_D":float(ld),
            "K_DL":float(KD),"K_d_first_two":float(Kd),
            "canonical_mass_matching_max_error_GeV":float(match_error),
            "full_six_by_six_vs_four_by_four_light_mass_relative_error":float(mass_error),
            "full_six_by_six_vs_four_by_four_CKM_modulus_error":float(ckm_error),
            "full_six_by_six_Jarlskog":float(J),
            "full_colored_determinant_phase":float(mp.arg(det)),
            "full_down_matrix_generalized_CP_error":float(cp_error),
            "symbolic_determinant_numerical_relative_error":float(det_error),
            "down_type_mass_singular_values_GeV":[float(mp.sqrt(x)) for x in ev]}


def main():
    result={"status":"Tree embedding checked; full radiative angle and UV quality not bounded",
            "anomalies":anomaly_checks(),"selection_rules":selection_checks(),
            "scalar_vacuum":scalar_checks(),"determinant":determinant_check(),
            "matching":numerical_matching()}
    text=json.dumps(result,indent=2)+"\n"
    (HERE/"embedding_results.json").write_text(text)
    print(text,end="")


if __name__=="__main__":
    main()
