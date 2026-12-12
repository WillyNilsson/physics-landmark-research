#!/usr/bin/env python3
"""Exact local basin for every derivative-free scalar-potential quality term.

This is a classical polynomial/EFT-potential certificate, not a resummation of
the round006 loop potential. The renormalizable boundary potential is retained;
its gauge-allowed CP'-odd dimension<=4 coefficients are not set by gauge symmetry.
All dimension>=5 CP-even real potential coefficients have absolute value <=1
in the explicitly enumerated conjugate-pair basis. The tail covers every degree.
"""
from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
import hashlib
import importlib.util
import itertools
import json
import math
from pathlib import Path
import sys

import mpmath as mp
import sympy as sp

sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
LAMBDA = F(2400000000000000000)
MF, EPS = F(100000), F(1,10)
MHAT, RATIO = F("374.5152576900933"), F("5.619865660388614")
H2 = F(246**2, 2)
U02 = (RATIO*MHAT)**2*(1+EPS**2)/EPS**2
U2 = U02/(1-2*U02/MF**2)
F0 = EPS*MF
DELTA = F(1,10)
RADIUS = F(1,10000)
NVAR, FINITE_DEGREE = 7, 6
FIELD_NAMES = ["X","Xc","chi","chic","eta1","eta1c","eta2","eta2c"]
CHARGES = [(1,0),(-1,0),(4,2),(-4,-2),(2,1),(-2,-1),(2,1),(-2,-1)]
TARGET = (1,1,1,1,0,0,-1)
COORDINATES = ["H_neutral_real/h0","X_real/f","chi_real/w",
               "eta1_real/u","eta1_imag/u","eta2_real/u","eta2_imag/u"]
ZERO = (0,)*NVAR


def rational(x):
    n,d=sp.fraction(x)
    return F(int(n),int(d))


def sqrt_interval(x, digits=45):
    scale=10**digits
    k=math.isqrt(x.numerator*scale*scale//x.denominator)
    lo,hi=F(k,scale),F(k+1,scale)
    assert lo*lo<=x<=hi*hi
    return lo,hi


def outward_up(x, digits=35):
    assert x>=0
    scale=10**digits
    return F((x.numerator*scale+x.denominator-1)//x.denominator,scale)


def zeros(n=NVAR):
    return [[F(0) for _ in range(n)] for _ in range(n)]


def diff(poly,i):
    result={}
    for powers,c in poly.items():
        if powers[i]:
            p=list(powers);p[i]-=1
            result[tuple(p)]=c*powers[i]
    return result


def combination(polys,weights):
    result={}
    for poly,w in zip(polys,weights):
        if not w:continue
        for powers,c in poly.items():result[powers]=result.get(powers,F(0))+w*c
    return {p:c for p,c in result.items() if c}


def poly_bound(poly,r):
    return sum((abs(c)*r**sum(p) for p,c in poly.items()),F(0))


def precondition(poly,P):
    grad=[diff(poly,i) for i in range(NVAR)]
    pg=[combination(grad,row) for row in P]
    return pg,[[diff(pg[i],j) for j in range(NVAR)] for i in range(NVAR)]


def catalog(max_degree=FINITE_DEGREE):
    out=[]
    for n in range(2,max_degree+1):
        for hp in range(n//2+1):
            ns=n-2*hp
            for inds in itertools.combinations_with_replacement(range(8),ns):
                if any(sum(CHARGES[i][k] for i in inds) for k in range(2)):continue
                powers=tuple(inds.count(i) for i in range(8))
                conj=tuple(powers[i^1] for i in range(8))
                if powers>conj:continue
                name="*".join(FIELD_NAMES[i] for i in inds) or "1"
                if hp:name+=f"*(HdagH)^{hp}"
                out.append({"name":name,"degree":n,"hpower":hp,"powers":powers,
                            "self_conjugate":powers==conj,
                            "CP_prime_odd":bool((powers[6]+powers[7])%2)})
    return out


def build_polynomials(delta=DELTA):
    z=sp.symbols("z0:7",real=True)
    t=[z[i]+TARGET[i] for i in range(NVAR)]
    h,x,w,a,b,p,q=t
    lam=F(1,2)*delta**2
    fx,ww,u2=F0/delta,MF/delta,U2/delta**2
    lh=F(125**2,4)/H2
    ab=lambda e:sp.expand(e*sp.conjugate(e))
    e1,e2=a+sp.I*b,p+sp.I*q
    V=sp.Rational(lh*H2**2)*(h*h-1)**2
    V+=sp.Rational(lam*fx**4)*(x*x-1)**2
    V+=sp.Rational(lam*ww**4)*(w*w-1)**2
    V+=sp.Rational(lam*u2**2)*((a*a+b*b-1)**2+(p*p+q*q-1)**2
                                     +ab(e1*e1-w)+ab(e2*e2+w))
    def convert(expr):
        return {p:rational(c) for p,c in sp.Poly(sp.expand(expr),*z).terms() if c}
    tree=convert(V)
    K=sp.hessian(V,z).subs(dict.fromkeys(z,0))
    _,DD=K.LDLdecomposition(hermitian=True)
    assert all(DD[i,i]>0 for i in range(NVAR))
    P=[[rational(c) for c in row] for row in K.inv().tolist()]
    polynomials=[]
    for op in catalog():
        powers=op["powers"]
        nx,nw,ne=sum(powers[:2]),sum(powers[2:4]),sum(powers[4:])
        assert nx%2==0 and ne%2==0
        amplitude=fx**nx*ww**nw*u2**(ne//2)*H2**op["hpower"]
        fields=[x,x,w,w,e1,sp.conjugate(e1),e2,sp.conjugate(e2)]
        raw=h**(2*op["hpower"])
        for field,n in zip(fields,powers):raw*=field**n
        real=raw if op["self_conjugate"] else raw+sp.conjugate(raw)
        factor=amplitude*LAMBDA**(4-op["degree"])
        polynomials.append((op,convert(sp.Rational(factor)*real)))
    return tree,P,polynomials,dict(f=fx,w=ww,u2=u2,lambda_s=lam)


def basin_certificate():
    tree,P,polys,params=build_polynomials()
    _,pt=precondition(tree,P)
    At=zeros()
    for i in range(NVAR):
        for j in range(NVAR):
            pt[i][j][ZERO]=pt[i][j].get(ZERO,F(0))-(1 if i==j else 0)
            assert pt[i][j][ZERO]==0
            At[i][j]=poly_bound(pt[i][j],RADIUS)
    b=[F(0)]*NVAR
    Aq=zeros()
    operator_responses=[]
    for op,poly in polys:
        if op["degree"]<5:continue
        pg,ph=precondition(poly,P)
        source=[pg[i].get(ZERO,F(0)) for i in range(NVAR)]
        for i in range(NVAR):
            b[i]+=abs(source[i])
            for j in range(NVAR):Aq[i][j]+=poly_bound(ph[i][j],RADIUS)
        operator_responses.append({**op,"linear_fractional_response":[float(-x) for x in source]})
    # Ordered words overcount all commuting monomials, including both members
    # of each non-self-conjugate pair and all allowed powers of HdagH.
    _,uu=sqrt_interval(params["u2"])
    _,hh=sqrt_interval(H2)
    S=(2*params["f"]+2*params["w"]+4*uu+hh)/LAMBDA
    B=1+2*RADIUS
    n=FINITE_DEGREE+1
    assert S*B<1
    tail_g=LAMBDA**4*S**n*(F(n)/(1-S)+S/(1-S)**2)
    T=S*B
    tail_h=LAMBDA**4*S**n*B**(n-2)*(F(n*(n-1))/(1-T)
                     +2*n*T/(1-T)**2+2*T*T/(1-T)**3)
    A=zeros()
    btail=[]
    for i in range(NVAR):
        # At delta>=.1 the singlet inverse tree Hessian grows as delta^2.
        # This very small tail is bounded using its maximum at delta=1.
        # Finite terms scale monotonically with delta^(2-n_s) in singlet
        # rows, or delta^(-n_s) in the Higgs row; n_s>=2 for a singlet row.
        ps=sum(map(abs,P[i]))/(DELTA**2 if i else 1)
        btail.append(ps*tail_g)
        b[i]+=btail[-1]
        for j in range(NVAR):A[i][j]=At[i][j]+Aq[i][j]+ps*tail_h
    # Exact rational outward rounding prevents denominator proliferation in
    # subsequent certificates. Acceptance never uses a floating-point root.
    b=list(map(outward_up,b))
    A=[[outward_up(x) for x in row] for row in A]
    k=max(map(sum,A))
    assert k<F(1,10)
    assert max(b)+k*RADIUS<RADIUS
    # Monotone positive iteration gives a rational componentwise envelope,
    # without using floating-point matrix inversion to accept the result.
    envelope=[RADIUS]*NVAR
    for _ in range(12):
        nxt=[outward_up(b[i]+sum(A[i][j]*envelope[j] for j in range(NVAR))) for i in range(NVAR)]
        assert all(0<=nxt[i]<=envelope[i] for i in range(NVAR))
        envelope=nxt
    assert max(envelope)<RADIUS
    return {"radius_exact":str(RADIUS),"delta":float(DELTA),"uniform_delta_interval":[0.1,1.0],
            "dimension":NVAR,"coordinate_order":COORDINATES,"target":list(TARGET),
            "finite_catalogue_counts":dict(Counter(x[0]["degree"] for x in polys)),
            "finite_CP_prime_odd_counts":dict(Counter(x[0]["degree"] for x in polys if x[0]["CP_prime_odd"])),
            "source_bound":list(map(float,b)),"source_tail_bound":list(map(float,btail)),
            "preconditioned_Hessian_row_bound":float(k),
            "preconditioned_Hessian_row_bound_exact":str(k),
            "mapping_margin":float(RADIUS-max(b)-k*RADIUS),
            "componentwise_fractional_envelope":list(map(float,envelope)),
            "componentwise_fractional_envelope_exact":[str(x) for x in envelope],
            "tree_hessian_positive_exact_LDL":True,
            "all_degree_tail_ratio_upper":float(S),
            "rational_contraction_and_positive_curvature":True,
            "quality_operator_responses":operator_responses,
            "lowest_CP_prime_odd_operators":[x[0] for x in polys if x[0]["degree"]<=4 and x[0]["CP_prime_odd"]],
            "scope":"Classical specified renormalizable potential plus every CP-even derivative-free potential operator of dimension>=5; no one-loop resummation"},envelope


def load_old_quality():
    path=REPO/"round_006/strong_cp_deformation/verify_dilated_quality.py"
    spec=importlib.util.spec_from_file_location("prior_quality",path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module,path


def quality_over_envelope(envelope):
    old,path=load_old_quality()
    eh,ex,ew,ea,eb,ep,eq=envelope
    er1,er2=ea+eb,ep+eq  # |1+z_R+i z_I|<=1+|z_R|+|z_I|.
    hl,hu=sqrt_interval(H2)
    ul,uu=sqrt_interval(U2)
    dl,du=sqrt_interval(MHAT**2*(1+2*U2/MF**2))
    hlow,hhigh=hl*(1-eh),hu*(1+eh)
    flow,fhigh=F0*(1-ex),F0*(1+ex)
    uhigh=[uu*(1+er1),uu*(1+er2)]
    mlow=[sqrt_interval(H2*y*y*(1+EPS**2 if i<2 else 1))[0]*(1-eh)
          for i,y in enumerate(old.YD)]
    dlow=dl*(1-ex)
    weights=[fhigh/(DELTA*LAMBDA)]*2+[MF*(1+ew)/(DELTA*LAMBDA)]*2
    weights += [uhigh[0]/(DELTA*LAMBDA)]*2+[uhigh[1]/(DELTA*LAMBDA)]*2
    hh=H2*(1+eh)**2/LAMBDA**2
    tail_ratio=sum(weights)+hhigh/LAMBDA
    tail=tail_ratio**(old.DEGREE+1)/(1-tail_ratio)
    def weight(op,kind):
        result=(hhigh if kind=="yukawa" else LAMBDA)*hh**op["hpower"]
        for i in op["indices"]:result*=weights[i]
        return result
    inv=old.zeros(6)
    phase=[[(0,0) for _ in range(6)] for _ in range(6)]
    for i in range(3):inv[i][i]=1/mlow[i]
    inv[3][3]=1/dlow
    for a in range(2):
        # X cancels exactly between the F-d and D-D renormalizable entries.
        inv[3][a]=uhigh[a]*F0/(dl*MF*mlow[a])
        inv[3][4+a]=uhigh[a]/(dlow*MF)
        inv[4+a][a]=fhigh/(MF*mlow[a])
        inv[4+a][4+a]=1/MF
        phase[3][a]=phase[3][4+a]=(1,0) if a==0 else (0,1)
    rows=[(1,0)]*3+[(2,1),(0,0),(0,0)]
    cols=[(1,0)]*3+[(1,1),(0,0),(0,0)]
    entries=old.zeros(6);first=F(0);first_tail=F(0)
    for i in range(6):
        for j in range(6):
            kind="yukawa" if i<3 else "mass"
            target=tuple(rows[i][k]-cols[j][k] for k in range(2))
            rem=(hhigh if kind=="yukawa" else LAMBDA)*tail
            entries[i][j]=rem
            first_tail+=inv[j][i]*rem
            for op in old.entry_operators(target,kind):
                val=weight(op,kind)
                entries[i][j]+=val
                ph=tuple(phase[j][i][k]+op["phase"][k] for k in range(2))
                if ph!=(0,0):first+=inv[j][i]*val
    _,nonlinear,down_cert=old.positive_scaling_certificate(old.matmul(inv,entries))
    down=first+first_tail+nonlinear
    upinv0=old.O.T.inv()*sp.diag(*[1/sp.Rational(y.numerator,y.denominator) for y in old.YU])*old.O.inv()
    upinv=[[F(abs(x))/hlow for x in row] for row in upinv0.tolist()]
    ops=old.entry_operators((0,0),"yukawa")
    upentry=sum((weight(o,"yukawa") for o in ops),F(0))+hhigh*tail
    upimag=sum((weight(o,"yukawa") for o in ops if o["phase"]!=(0,0)),F(0))+hhigh*tail
    _,un,_=old.positive_scaling_certificate(old.matmul(upinv,[[upentry]*3 for _ in range(3)]))
    up=upimag*sum(map(sum,upinv))+un
    ops=old.entry_operators((-1,0),"mass")
    eentry=sum((weight(o,"mass") for o in ops),F(0))+LAMBDA*tail
    eimag=sum((weight(o,"mass") for o in ops if o["phase"]!=(0,0)),F(0))+LAMBDA*tail
    _,en,_=old.positive_scaling_certificate([[eentry/flow]])
    exotic=eimag/flow+en
    direct=tail
    for op in old.MONOMIALS:
        conj=tuple(op["powers"][i^1] for i in range(8))
        if (op["degree"]>0 and op["charge"]==(0,0) and op["phase"]!=(0,0)
                and op["powers"]<conj):direct+=weight(op,"mass")/LAMBDA
    total=down+up+exotic+direct
    assert total<F(1,10**10)
    baseline=old.benchmark(EPS,MF,DELTA)
    assert float(total)>=baseline["total_tree_quality_bound"]
    return {"total_tree_quality_bound_over_vacuum_basin":float(total),
            "uniform_delta_interval":[0.1,1.0],
            "uniformity_reason":"Fixed inverse-matrix envelope; every singlet monomial weight and every positive tail decreases as delta increases. The positive rational similarity weights from delta=.1 remain a valid upper certificate.",
            "baseline_fixed_magnitude_bound":baseline["total_tree_quality_bound"],
            "down_bound":float(down),"up_bound":float(up),"exotic_E_bound":float(exotic),
            "direct_theta_bound":float(direct),
            "uniform_in_both_eta_phases":True,
            "renormalizable_inverse_enlarged_with_vacuum_box":True,
            "exact_X_cancellation_in_D_to_light_inverse_retained":True,
            "mass_modulus_fractional_envelopes":{"H":float(eh),"X":float(ex),"chi":float(ew),
                                                   "eta1":float(er1),"eta2":float(er2)},
            "down_similarity_certificate":down_cert,
            "reused_helper_source":str(path.relative_to(REPO)),
            "reused_helper_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),
            "scope":"Simultaneous independent potential and mass/topological coefficient boxes; classical local vacuum and tree theta only"}


def main():
    basin,envelope=basin_certificate()
    print("all-degree potential basin certified",flush=True)
    quality=quality_over_envelope(envelope)
    zero=quality_over_envelope([F(0)]*NVAR)
    assert zero["total_tree_quality_bound_over_vacuum_basin"]==zero["baseline_fixed_magnitude_bound"]
    result={"status":"Exact rational all-degree classical local vacuum basin and phase-uniform tree-quality envelope",
            "potential_coefficient_basis":"For each gauge-invariant monomial O: c O if self-conjugate, c(O+O*) otherwise; real |c|<=1, canonical dimension>=5",
            "fixed_renormalizable_boundary":True,"delta":float(DELTA),"cutoff_GeV":float(LAMBDA),
            "zero_envelope_reproduces_published_fixed_magnitude_bound":True,
            "basin":basin,"tree_quality":quality,
            "not_claimed":["Global minimum outside the local EFT basin","Radiatively generated renormalizable CP-prime-odd boundary terms", "Nonlinear complete one-loop basin bound", "Quality-insertion loop theta or total physical theta"]}
    (HERE/"potential_quality_results.json").write_text(json.dumps(result,indent=2)+"\n")
    summary={"source":basin["source_bound"],"contraction":basin["preconditioned_Hessian_row_bound"],
             "fractional_envelope":basin["componentwise_fractional_envelope"],
             "catalogue":basin["finite_catalogue_counts"],"odd":basin["finite_CP_prime_odd_counts"],
             "quality":quality["total_tree_quality_bound_over_vacuum_basin"]}
    print(json.dumps(summary,indent=2))


if __name__=="__main__":main()
