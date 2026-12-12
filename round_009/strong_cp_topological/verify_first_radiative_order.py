#!/usr/bin/env python3
"""Direct-topological coupling audit at one extra boson exchange.

The proof is in FIRST_RADIATIVE_ORDER.md. This program checks its exact
coupling identities and actual finite-gauge eigenmodes; it does not replace
direct topological matching by a mass-determinant formula.
"""
from __future__ import annotations
import importlib.util
import json
from pathlib import Path
import sys
import mpmath as mp
import sympy as sp

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SPECTRUM = ROOT / "round_006/strong_cp_spectrum"
MATCHING = ROOT / "round_008/strong_cp_matching"
sys.path.insert(0, str(SPECTRUM))
sys.path.insert(0, str(MATCHING))
from verify_zero_mixing_continuation import ZeroMixingModel
from compute_gaugeless_mass_phase import model, _prev, maxabs


def exact_checks():
    a,b,c,d,mu,md,v = sp.symbols("a b c d mu md v", real=True, nonzero=True)
    z=a+sp.I*b
    pair_products = {
        "neutral_even": c*d,
        "neutral_odd": (sp.I*c)*(sp.I*d),
        "charged_real": (z*md/v)*(-sp.conjugate(z)*mu/v),
        "charged_imaginary": (sp.I*z*md/v)*(sp.I*sp.conjugate(z)*mu/v),
        "charged_vector_LL": z*sp.conjugate(z),
        "neutral_vector_LR": c*d,
    }
    residuals={k:sp.simplify(sp.im(x)) for k,x in pair_products.items()}
    assert all(x==0 for x in residuals.values())
    # A general real rotation of the two charged real fields preserves the
    # pointwise product, so an arbitrary charged-field phase is harmless.
    h,k=sp.symbols("h k",real=True)
    charged=(h+sp.I*k)*z*md/v
    reverse=(-h+sp.I*k)*sp.conjugate(z)*mu/v
    assert sp.simplify(sp.im(charged*reverse))==0
    # The complete colored determinant has a real phase for any singlet
    # vacuum, including its tadpole displacement, on the selected sign branch.
    xr,xi,g1r,g1i,g2r,g2i,m1,m2,m3,MF,ld,le,f=sp.symbols(
        "xr xi g1r g1i g2r g2i m1 m2 m3 MF ld le f",real=True)
    X=xr+sp.I*xi
    M=sp.Matrix([[m1,0,0,0,0,0],[0,m2,0,0,0,0],[0,0,m3,0,0,0],
                 [0,0,0,ld*X,g1r+sp.I*g1i,g2r+sp.I*g2i],
                 [f*sp.conjugate(X),0,0,0,MF,0],
                 [0,f*sp.conjugate(X),0,0,0,MF]])
    colored=sp.expand(M.det()*le*sp.conjugate(X))
    expected=m1*m2*m3*MF**2*ld*le*(xr*xr+xi*xi)
    assert sp.expand(colored-expected)==0
    return {
        "all_pointwise_pair_imaginary_parts": {k:str(x) for k,x in residuals.items()},
        "arbitrary_real_charged_field_rotation":True,
        "full_colored_tadpole_determinant_identity":True,
        "determinant_expression":str(expected),
    }


def actual_modes(delta_text="0.1", xi_text="1", kinetic_stress=False):
    mp.mp.dps=90
    _,higgs_y,vev=model(90)
    _,down,up,O,R,S,V,Z,Yh,Vref,neutral,vev=_prev.parameters()
    tree=ZeroMixingModel(delta_text)
    mp.mp.dps=90
    if kinetic_stress:
        tree.K[0,1]=tree.K[1,0]=mp.mpf(".02")
        tree.K[0,2]=tree.K[2,0]=mp.mpf("-.005")
        diag=mp.diag([1/tree.gy,1/tree.ga,1/tree.gt])
        tree.Z=diag*tree.K*diag
        eig,U=mp.eigsy(tree.Z)
        assert min(eig)>0
        tree.C=U*mp.diag([1/mp.sqrt(x) for x in eig])*U.T
        tree.generators=tree.make_generators()
    d=tree.delta
    raw=[mp.matrix(10,10) for _ in range(12)]
    for physical,canonical in [(0,2),(1,3),(2,0),(3,1)]:
        raw[canonical][:9,:9]=higgs_y[physical][:9,9:18].conjugate()
    bare=[mp.matrix(6,6) for _ in range(8)]
    rt=mp.sqrt(2)
    bare[0][3,3]=tree.ld/rt
    bare[0][4,0]=bare[0][5,1]=d/rt
    bare[1][3,3]=mp.j*tree.ld/rt
    bare[1][4,0]=bare[1][5,1]=-mp.j*d/rt
    bare[4][3,4]=-d/rt
    bare[5][3,4]=-mp.j*d/rt
    bare[6][3,5]=-d/rt
    bare[7][3,5]=-mp.j*d/rt
    P=mp.diag([1,mp.j,1,1,1,mp.j])
    for k,C in enumerate(bare):
        raw[4+k][3:9,3:9]=R.T*P.H*C*P*S
    raw[4][9,9]=tree.le/rt
    raw[5][9,9]=-mp.j*tree.le/rt
    parity=[1,-1,1,-1,1,-1,1,-1,1,-1,-1,1]
    q=sp.symbols("q0:12",real=True)
    reflected=tree.V0poly.subs({q[i]:parity[i]*q[i] for i in range(12)},simultaneous=True)
    assert sp.expand(reflected-tree.V0poly)==0
    G=tree.gamma(tree.point)
    A=tree.tree_hessian(tree.point)+mp.mpf(xi_text)*G*G.T
    J=mp.diag(parity)
    assert maxabs(A-J*A*J)<mp.mpf("1e-75")
    # Keep electric charge and CP parity blocks separate even at degeneracy.
    blocks=[("charged_real",[0]),("charged_imaginary",[1]),
            ("neutral_even",[2,4,6,8,11]),("neutral_odd",[3,5,7,9,10])]
    scalars=[];largest_scalar=mp.mpf(0);scalar_entries=0
    for name,ids in blocks:
        vals,U=mp.eigsy(mp.matrix([[A[i,j] for j in ids] for i in ids]))
        for col,ms in enumerate(vals):
            assert ms>0
            C=sum((raw[i]*U[j,col] for j,i in enumerate(ids)),mp.matrix(10,10))
            err=max(abs(mp.im(C[i,j]*C[j,i])) for i in range(10) for j in range(10))
            largest_scalar=max(largest_scalar,err);scalar_entries+=100
            bad=mp.mpf(0)
            if name=="neutral_even":bad=maxabs(C.apply(mp.im))
            if name=="neutral_odd":bad=maxabs(C.apply(mp.re))
            assert max(err,bad)<mp.mpf("1e-75")
            scalars.append({"block":name,"mass_GeV":mp.sqrt(ms)*tree.scale,
                            "pair_CP_residual":err,"neutral_parity_residual":bad})
    # Physical neutral gauge eigenstates: W3 and the three canonically
    # normalized abelian directions. Neutral-SM re-embedding charges are used.
    QL=[mp.diag([0,0,0,1,-1,-1]),mp.diag([0,0,0,1,0,0])]
    QR=[mp.diag([0,0,0,0,-1,-1]),mp.diag([0,0,0,1,0,0])]
    yl=mp.diag([mp.mpf(1)/6]*3+[-mp.mpf(1)/3]*3)
    yr=-mp.eye(6)/3
    tl=mp.diag([-mp.mpf(1)/2]*3+[0]*3)
    gensL=[];gensR=[]
    for idx in [2,3,4,5]:
        L=mp.matrix(10,10);RR=mp.matrix(10,10)
        if idx==2:
            L[:3,:3]=mp.eye(3)*tree.g2/2
            L[3:9,3:9]=R.T*(tree.g2*tl)*R
        else:
            cy,ca,ct=[tree.C[idx-3,j] for j in range(3)]
            L[:3,:3]=mp.eye(3)*cy/6
            RR[:3,:3]=mp.eye(3)*2*cy/3
            L[3:9,3:9]=R.T*(cy*yl+ca*QL[0]+ct*QL[1])*R
            RR[3:9,3:9]=S.T*(cy*yr+ca*QR[0]+ct*QR[1])*S
            L[9,9]=cy/3-ca-ct
            RR[9,9]=cy/3-ct
        gensL.append(L);gensR.append(RR)
    ids=[2,3,4,5];MG=G.T*G
    vals,U=mp.eigsy(mp.matrix([[MG[i,j] for j in ids] for i in ids]))
    vectors=[];largest_vector=mp.mpf(0);vector_entries=0
    for col,ms in enumerate(vals):
        L=sum((gensL[j]*U[j,col] for j in range(4)),mp.matrix(10,10))
        RR=sum((gensR[j]*U[j,col] for j in range(4)),mp.matrix(10,10))
        err=max(abs(mp.im(X[i,j]*Y[j,i])) for X in [L,RR] for Y in [L,RR]
                for i in range(10) for j in range(10))
        assert err<mp.mpf("1e-75")
        largest_vector=max(largest_vector,err);vector_entries+=400
        vectors.append({"mass_GeV":mp.sqrt(abs(ms))*tree.scale if abs(ms)>mp.mpf("1e-75") else mp.mpf(0),
                        "pair_CP_residual":err})
    # Two real charged vectors have only left couplings.
    for factor in [mp.mpf(1),-mp.j]:
        L=mp.matrix(10,10)
        L[:3,3:9]=tree.g2*factor*V/2
        L[3:9,:3]=L[:3,3:9].H
        err=max(abs(mp.im(L[i,j]*L[j,i])) for i in range(10) for j in range(10))
        assert err<mp.mpf("1e-75");vector_entries+=100
        largest_vector=max(largest_vector,err)
    return {"delta":delta_text,"xi":xi_text,"kinetic_mixing_stress":kinetic_stress,
            "scalar_modes":scalars,"neutral_vectors":vectors,
            "scalar_pair_entries":scalar_entries,"vector_pair_entries":vector_entries,
            "maximum_scalar_pair_CP_residual":largest_scalar,
            "maximum_vector_pair_CP_residual":largest_vector,
            "scalar_potential_CP_prime_exact":True,
            "physical_up_input":"Literal round007 matrix diagonalized again; nominal eigenvalues not substituted"}


def strings(x):
    if isinstance(x,dict):return {k:strings(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [strings(v) for v in x]
    if isinstance(x,(mp.mpf,mp.mpc)):return mp.nstr(x,42)
    return x


def main():
    cases=[actual_modes("0.1","1"),actual_modes("1","0.3"),
           actual_modes("0.1","2.7",True)]
    result={
        "status":"Direct one-extra-boson-exchange CP tensors vanish pointwise in the aligned renormalizable model",
        "exact":exact_checks(),"finite_gauge_cases":cases,
        "all_checks_passed":True,
        "loop_counting":"One radiative order for theta; two Feynman loops including the colored loop carrying the anomalous gluon normalization",
        "scope":"Actual scalar and vector pair tensors plus exact analytic reality/tadpole identities. Direct gluonic matching is inferred from its CP-odd coupling structure, not equated to a p=0 mass phase.",
        "not_claimed":["Two-extra-boson-exchange direct matching","Quality-induced scalar/fermion misalignment",
                       "Total physical theta bound","A new general matching formula","Lean or external acceptance"],
        "proof":"FIRST_RADIATIVE_ORDER.md",
    }
    text=json.dumps(strings(result),indent=2)+"\n"
    (HERE/"first_radiative_order_results.json").write_text(text)
    print(text)


if __name__=="__main__":
    main()
