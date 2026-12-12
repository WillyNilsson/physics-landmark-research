#!/usr/bin/env python3
"""Explicit scalar-potential phase forces; none of these numbers is theta.

Checks an allowed dimension-five potential perturbation and the complete
CP'-odd gaugeless two-loop charged-Goldstone potential at the stated zero-tree-
portal boundary. Gauge/W diagrams, arbitrary renormalizable CP'-odd boundary
terms and a full loop-corrected nonlinear vacuum certificate are excluded.
"""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import mpmath as mp
import sympy as sp

from verify_potential_quality import (DELTA, F0, LAMBDA, MF, U2, H2)

HERE=Path(__file__).resolve().parent
REPO=HERE.parents[1]
mp.mp.dps=85


def M(x):
    return mp.mpf(x.numerator)/x.denominator if hasattr(x,"numerator") else mp.mpf(x)


def exact_checks():
    yu,yd,mu,md=sp.symbols("yu yd mu md",positive=True)
    mass=sp.Matrix([[0,0,mu,0],[0,0,0,md],[mu,0,0,0],[0,md,0,0]])
    Ys=[]
    for a,b in [(yd/sp.sqrt(2),-yu/sp.sqrt(2)),
                (sp.I*yd/sp.sqrt(2),sp.I*yu/sp.sqrt(2))]:
        Y=sp.zeros(4);Y[0,3]=Y[3,0]=a;Y[1,2]=Y[2,1]=b
        Ys.append(Y)
    ffs=sum(sp.Rational(1,2)*sum(sp.conjugate(x)*x for x in Y) for Y in Ys)
    bar=sum(sp.Rational(1,4)*sum(Y[i,j]*(mass*Y*mass.T)[i,j]
                               for i in range(4) for j in range(4)) for Y in Ys)
    bar=sp.simplify(bar+sp.conjugate(bar))
    assert sp.simplify(ffs-yu**2-yd**2)==0
    assert sp.simplify(bar+2*yu*yd*mu*md)==0
    x,y,I,Jx,Jy=sp.symbols("x y I Jx Jy",real=True)
    K=(x+y)*(Jx*Jy+(x+y)*I)-4*x*y*I
    assert sp.expand(K-((x+y)*Jx*Jy+(x-y)**2*I))==0
    Kdot=sp.diff(K,Jx)*(-x)+sp.diff(K,Jy)*(-y)+sp.diff(K,I)*(Jx+Jy-x-y)
    expected=x*(x-3*y)*Jx+y*(y-3*x)*Jy-(x-y)**2*(x+y)
    assert sp.expand(Kdot-expected)==0
    m1,m2,d,f,u,mf=sp.symbols("m1 m2 D f u MF",positive=True)
    down=sp.Matrix([[m1,0,0,0,0],[0,m2,0,0,0],[0,0,d,-u,-u],
                    [f,0,0,mf,0],[0,f,0,0,mf]])
    H=down*down.T
    assert all((H**n)[0,1]==0 for n in range(4))
    assert sp.expand((H**4)[0,1]-m1*m2*f*f*u*u*mf*mf)==0
    # Gauge-allowed CP'-odd mass term: a concrete finite phase displacement.
    alpha,k,U,mix=sp.symbols("alpha k U mix",real=True,positive=True)
    phaseV=-4*k*U**4*sp.cos(2*alpha)-2*mix*U**2*sp.sin(2*alpha)
    assert sp.simplify(sp.diff(phaseV,alpha)
                      -(8*k*U**4*sp.sin(2*alpha)-4*mix*U**2*sp.cos(2*alpha)))==0
    return {"two_real_Goldstone_Weyl_multiplicity_FFS":"yu^2+yd^2",
            "chirality_flip_coefficient":"-2*yu*yd*mu*md",
            "kernel_identity_exact":True,"kernel_scale_derivative_exact":True,
            "exact_down_GIM_moments_zero_through":3,
            "fourth_down_moment":"m1*m2*f^2*u^2*MF^2",
            "renormalizable_eta_mix_fixed_radius_phase":"alpha=-beta=atan(m12sq/(2*kappa*U^2))/2"}


def I0xy(x,y,q2):
    if x<y:x,y=y,x
    if x==0:return mp.mpf(0)
    lx=mp.log(x/q2)
    if y==0:return x*(-lx*lx/2+2*lx-mp.mpf("2.5")-mp.pi**2/6)
    ly=mp.log(y/q2)
    if x==y:return x*(-lx*lx+4*lx-5)
    return ((x-y)*(mp.polylog(2,y/x)-mp.log(x/y)*mp.log((x-y)/q2)
                    +lx*lx/2-mp.pi**2/6)
            -mp.mpf("2.5")*(x+y)+2*x*lx+2*y*ly-x*lx*ly)


def J(x,q2):
    return x*(mp.log(x/q2)-1) if x else mp.mpf(0)


def kernel(x,y,q2):
    return (x+y)*J(x,q2)*J(y,q2)+(x-y)**2*I0xy(x,y,q2)


def model():
    path=REPO/"round_006/strong_cp_deformation/verify_dilated_quality.py"
    spec=importlib.util.spec_from_file_location("prior_quality_for_phase",path)
    old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
    mf=M(MF);vh=mp.sqrt(M(H2));u=mp.sqrt(M(U2));f=M(F0)
    eps=f/mf
    bareD=M(old.MHAT)*mp.sqrt(1+2*u*u/mf**2)
    O=mp.matrix([[mp.mpf(str(x)) for x in row] for row in old.O.tolist()])
    Yu=O*mp.diag([M(y) for y in old.YU])*O.T
    Hu=Yu*Yu.T
    x,Ou=mp.eigsy(Hu*vh**2/mf**2)
    md=mp.matrix(6)
    for i in range(3):
        md[i,i]=vh*M(old.YD[i])*(mp.sqrt(1+eps**2) if i<2 else 1)/mf
    md[3,3]=bareD/mf
    md[3,4]=md[3,5]=-u/mf
    md[4,0]=md[5,1]=f/mf
    md[4,4]=md[5,5]=1
    y,R=mp.eigsy(md*md.T)
    return mf,vh,u,Hu,x,Ou,y,R,md


def two_loop_force():
    mf,vh,u,Hu,x,Ou,y,R,md=model()
    nc=3
    norm=nc/(16*mp.pi**2)**2/(vh/mf)**2*mf**4
    ci=[Ou[0,i]*Ou[1,i] for i in range(3)]
    dj=[R[0,j]*R[1,j] for j in range(6)]
    def amplitude(q2):
        return 2*norm*sum(ci[i]*dj[j]*kernel(x[i],y[j],q2)
                          for i in range(3) for j in range(6))
    A=amplitude(mp.mpf(1))
    gim_up=abs(sum(ci))
    gim_down=[abs(sum(dj[j]*y[j]**n for j in range(6))) for n in range(4)]
    assert max([gim_up]+gim_down)<mp.mpf("1e-70")
    F12=sum(dj[j]*y[j]*J(y[j],1) for j in range(6))*mf**4
    adot=mp.diff(lambda z:amplitude(mp.exp(z)),mp.mpf(0))
    expected=-6*nc/(16*mp.pi**2)**2*Hu[0,1]*F12
    assert abs(adot-expected)<mp.mpf("1e-55")
    # mu d/dmu = 2 d/dlog(mu^2). The Yukawa beta insertion in V1 is
    # +12 Nc Hu12 F12/(16pi^2)^2, and cancels this derivative exactly.
    beta_insertion=12*nc/(16*mp.pi**2)**2*Hu[0,1]*F12
    assert abs(2*adot+beta_insertion)<mp.mpf("1e-55")
    # Independent direct complex-matrix diagonalization, not a phase reweight
    # of the real eigenvectors used to derive the amplitude.
    def direct_potential(alpha,beta,q2=mp.mpf(1)):
        mat=mp.matrix(md)
        mat[3,4]=-u/mf*mp.exp(mp.j*alpha)
        mat[3,5]=mp.j*u/mf*mp.exp(mp.j*beta)
        yy,U=mp.eighe(mat*mat.H)
        V=Ou.T*U[:3,:]
        value=norm*sum(abs(V[i,j])**2*kernel(x[i],yy[j],q2)
                       for i in range(3) for j in range(6))
        mass_error=max(abs(yy[j]-y[j]) for j in range(6))
        assert mass_error<mp.mpf("1e-70")
        return mp.re(value)
    step=mp.mpf(".001")
    finite=(direct_potential(0,step)-direct_potential(0,-step))/(2*mp.sin(step))
    assert abs(finite-A)<mp.mpf("1e-55")
    # Special-function limits audit the cancellation-prone I implementation.
    xx=mp.mpf(".7");tiny=mp.mpf("1e-25")
    degenerate=abs(I0xy(xx,xx*(1-tiny),1)-I0xy(xx,xx,1))
    massless=abs(I0xy(xx,tiny,1)-I0xy(xx,0,1))
    assert max(degenerate,massless)<mp.mpf("1e-20")
    phases=[]
    for delta in [mp.mpf(1),mp.mpf(".1")]:
        kappa=mp.mpf(".5")*delta**2
        U=u/delta
        alpha=A/(8*kappa*U**4)
        phases.append({"delta":float(delta),"alpha_leading_two_loop":float(alpha),
                       "beta_leading_two_loop":float(-alpha)})
    return {"scheme":"MSbar gaugeless potential, zero tree H-singlet portals; g=0 charged Goldstone, mu=MF",
            "A_GeV4":mp.nstr(A,45),"potential_odd":"A*sin(beta-alpha)",
            "phase_convention":"eta1=U exp(i alpha), eta2=-i U exp(i beta), chi real positive",
            "two_loop_phase_response":phases,
            "dA_dlog_mu_squared_GeV4":mp.nstr(adot,45),
            "betaYd_insertion_into_V1_odd_amplitude_GeV4":mp.nstr(beta_insertion,45),
            "RG_scale_cancellation_absolute_error_GeV4":float(abs(2*adot+beta_insertion)),
            "direct_complex_matrix_phase_check_error_GeV4":float(abs(finite-A)),
            "special_I_degenerate_limit_error":float(degenerate),
            "special_I_massless_limit_error":float(massless),
            "up_GIM_residual":float(gim_up),"down_GIM_residuals":list(map(float,gim_down)),
            "Hu12_literal_rounded_O_input":mp.nstr(Hu[0,1],35),
            "scope":"Two-loop scalar-potential force, not theta; W/gauge graphs and generic CP-prime-odd boundary terms excluded"}


def planck_operator_response():
    out=[]
    for dtext in ["1",".1"]:
        delta=mp.mpf(dtext)
        w=M(MF)/delta;u2=M(U2)/delta**2
        k=mp.mpf(".5")*delta**2
        c=u2/w;cutoff=M(LAMBDA)
        aa=2*k*c
        def bb(W):return W*W/cutoff
        def SS(W):return mp.sqrt(aa*aa+bb(W)**2)
        def radius2(W):return (2*k*u2+W*SS(W))/(4*k)
        def equation(W):
            return (4*k*W*(W*W-w*w)+4*k*c*c*W
                    -2*radius2(W)*(aa*aa+3*bb(W)**2)/SS(W))
        W=mp.findroot(equation,w,solver="newton",tol=mp.mpf("1e-70"))
        radius=mp.sqrt(radius2(W));alpha=-mp.atan(bb(W)/aa)/2
        first=-w**3/(4*k*u2*cutoff)
        assert abs(alpha-first)<abs(first)*mp.mpf("1e-15")
        # All first derivatives vanish in the exact equal-radius/common-phase
        # solution. Other radial coordinates have no source for this operator.
        assert abs(equation(W))<mp.mpf("1e-55")
        out.append({"delta":float(delta),"phase_alpha_equals_beta":mp.nstr(alpha,45),
                    "leading_phase":mp.nstr(first,45),
                    "chi_fractional_shift":mp.nstr(W/w-1,35),
                    "eta_radius_fractional_shift":mp.nstr(radius/mp.sqrt(u2)-1,35),
                    "relative_eta_phase_remains_minus_pi_over_two":True})
    return {"operator":"(chi^dagger eta1 eta2)|chi|^2/Lambda+h.c., coefficient+1",
            "gauge_invariant_and_CP_even":True,"CP_prime_odd":True,
            "tree_colored_theta_remains_zero":True,"cases":out}


def main():
    result={"exact":exact_checks(),"gaugeless_two_loop":two_loop_force(),
            "dimension_five_potential_example":planck_operator_response(),
            "not_claimed":["Complete gauge-dependent two-loop vacuum", "Physical theta", "Full RG flow from a UV boundary", "Global potential minimum"]}
    (HERE/"phase_force_results.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))


if __name__=="__main__":main()
