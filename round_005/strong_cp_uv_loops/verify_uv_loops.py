#!/usr/bin/env python3
"""One-loop checks for the aligned gauged tree embedding.

This verifies the exact heavy-fermion effective potential, its expansion,
CP covariance, charged-current coupling identities, and specified hierarchy
diagnostics. It does not compute or bound all mixed higher-loop theta terms.
No previous-round files or network access are required.
"""
from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
NC = 3


def symbolic_checks():
    t, x, r, d, z = sp.symbols("t x r d z", positive=True)
    ell, s = sp.symbols("ell s", real=True)
    a, b = d*x+r, t+x
    # Characteristic polynomial of the 3x3 nonzero H=0 fermion block.
    eta1, eta2 = sp.symbols("eta1 eta2", real=True)
    C = sp.Matrix([[d*x+eta1**2+eta2**2, -sp.sqrt(t)*eta1, -sp.sqrt(t)*eta2],
                   [-sp.sqrt(t)*eta1, t+x, 0],[-sp.sqrt(t)*eta2, 0,t+x]])
    expected = (z-b)*((z-a)*(z-b)-t*r)
    assert sp.expand((z*sp.eye(3)-C).det()-expected.subs(r,eta1**2+eta2**2)) == 0
    assert sp.expand(a*b-t*r-x*(d*b+r)) == 0

    # An expansion in s counts x,r as dimension-two backgrounds. The
    # lower eigenvalue does not contribute to the heavy branch potential.
    ap, bp = d*s*x+s*r, t+s*x
    lp = (ap+bp+sp.sqrt((bp-ap)**2+4*t*s*r))/2
    lp1 = sp.simplify(sp.diff(lp,s).subs(s,0))
    lp2 = sp.simplify(sp.diff(lp,s,2).subs(s,0)/2)
    assert lp1 == x+r
    assert sp.simplify(lp2+(1-d)*x*r/t) == 0
    # F(t)=t^2(log(t/mu^2)-3/2), F'=2t(ell-1), F''=2ell.
    field_degree_two = 2*t*(ell-1)*(2*x+r)
    field_degree_four = sp.expand(2*t*(ell-1)*lp2+ell*((x+r)**2+x**2))
    expected_four = ell*(2*x*x+r*r)+2*(1+d*(ell-1))*x*r
    assert sp.simplify(field_degree_four-expected_four) == 0
    # At eta=0 one heavy eigenvalue per flavor has delta lambda = y^2*x*z/t.
    y = sp.symbols("y", positive=True)
    lh = (t+x+y*y*z+sp.sqrt((t+x-y*y*z)**2+4*y*y*z*x))/2
    hz = sp.simplify(sp.diff(lh,z).subs(z,0))
    assert sp.simplify(hz-y*y*x/(t+x)) == 0
    return {
        "H_zero_characteristic_polynomial":"(lambda-b)[(lambda-a)(lambda-b)-M^2 rho]",
        "lambda_plus_first_order":str(lp1),
        "lambda_plus_second_order":str(lp2),
        "heavy_CW_background_quadratic_before_minus_Nc_over_16pi2":str(field_degree_two),
        "heavy_CW_background_quartic_before_minus_Nc_over_16pi2":str(expected_four),
        "Higgs_derivative_at_eta_zero":str(hz),
    }


def mass_matrix(M, X, eta, ld, h=0.0, yd=(0.07,0.12,0.2)):
    out = np.zeros((6,6), dtype=complex)
    out[:3,:3] = np.diag(np.asarray(yd)*h)
    out[3,3] = ld*X
    out[3,4:6] = -np.asarray(eta)
    out[4,0] = np.conj(X)
    out[5,1] = np.conj(X)
    out[4,4] = out[5,5] = M
    return out


def spectral_and_CP_checks():
    rng = np.random.default_rng(20261211)
    P = np.diag([1,-1,1,1,1,-1])
    max_spec = max_phase = max_cp = 0.0
    for _ in range(128):
        M = rng.uniform(1,3)
        X = rng.uniform(.03,.4)*np.exp(1j*rng.uniform(-np.pi,np.pi))
        eta = rng.uniform(.02,.5,2)*np.exp(1j*rng.uniform(-np.pi,np.pi,2))
        ld = rng.uniform(.01,.3)
        mat = mass_matrix(M,X,eta,ld)
        vals = np.linalg.eigvalsh(mat@mat.conj().T)[-3:]
        x,r = abs(X)**2,float(np.vdot(eta,eta).real)
        a,b = ld*ld*x+r,M*M+x
        lp = (a+b+np.sqrt((b-a)**2+4*M*M*r))/2
        lm = x*(ld*ld*b+r)/lp
        target = np.sort([lm,b,lp])
        max_spec = max(max_spec,float(np.max(abs(vals-target))/lp))
        # The full down determinant's singular spectrum remains phase blind
        # for diagonal Yd, including nonzero Higgs background.
        h = rng.uniform(.01,.2)
        mm1 = mass_matrix(M,X,eta,ld,h)
        mm2 = mass_matrix(M,abs(X),abs(eta),ld,h)
        v1 = np.linalg.eigvalsh(mm1@mm1.conj().T)
        v2 = np.linalg.eigvalsh(mm2@mm2.conj().T)
        max_phase = max(max_phase,float(np.max(abs(v1-v2))/lp))
        cp_eta = np.array([eta[0].conjugate(),-eta[1].conjugate()])
        cp_mat = mass_matrix(M,X.conjugate(),cp_eta,ld,h)
        max_cp = max(max_cp,float(np.max(abs(P@mm1.conjugate()@P-cp_mat))))
    assert max_spec<1e-13 and max_phase<1e-13 and max_cp<1e-14
    return {"random_backgrounds":128,"relative_spectrum_error":max_spec,
            "relative_full_Higgs_phase_independence_error":max_phase,
            "generalized_CP_covariance_error":max_cp}


def charged_current_checks():
    rng = np.random.default_rng(308005)
    P = np.zeros((3,6)); P[:3,:3] = np.eye(3)
    max_R = max_L = max_im = max_weighted = 0.0
    for _ in range(128):
        # More general lower blocks than the benchmark are allowed here.
        # The charged-current identity needs only that P M_d = v Y_H.
        md = rng.normal(size=(6,6))+1j*rng.normal(size=(6,6))
        md[:3,:3] = rng.normal(size=(3,3))
        md[:3,3:] = 0
        mu = rng.normal(size=(3,3))
        v = 1.7
        Uu,su,Vhu = np.linalg.svd(mu)
        Ud,sd,Vhd = np.linalg.svd(md)
        Vu,Vd = Vhu.conj().T,Vhd.conj().T
        V = Uu.conj().T@P@Ud
        gR = Uu.conj().T@(P@md/v)@Vd
        gL = Vu.conj().T@(mu.conj().T/v)@P@Ud
        max_R = max(max_R,float(np.max(abs(gR-V@np.diag(sd)/v))))
        max_L = max(max_L,float(np.max(abs(gL-np.diag(su)@V/v))))
        pair = gR*np.conj(gL)
        max_im = max(max_im,float(np.max(abs(pair.imag))))
        # Arbitrary real mass functions, including nondecoupling spectra,
        # multiply these pointwise real products.
        weight = rng.normal(size=(3,6))
        max_weighted = max(max_weighted,float(abs(np.sum(weight*pair).imag)))
    assert max_R<5e-14 and max_L<5e-14 and max_im<5e-14 and max_weighted<1e-13
    return {"random_mass_matrices":128,"gR_identity_error":max_R,
            "gL_identity_error":max_L,"largest_pairwise_CP_odd_product":max_im,
            "arbitrary_real_kernel_imaginary_part":max_weighted}


def mp_heavy(M,x,r,ld):
    a,b = ld*ld*x+r,M*M+x
    disc = mp.sqrt((b-a)**2+4*M*M*r)
    lp = (a+b+disc)/2
    lm = x*(ld*ld*b+r)/lp
    wp = (1+(b-a)/disc)/2
    return b,lp,lm,wp


def mp_cw(M,x,r,ld,mu=None):
    if mu is None: mu=M
    b,lp,_,_ = mp_heavy(M,x,r,ld)
    F = lambda y:y*y*(mp.log(y/(mu*mu))-mp.mpf("1.5"))
    return -NC/(16*mp.pi**2)*(F(b)+F(lp))


def higgs_derivative_check():
    mp.mp.dps = 70
    M,x,r,ld = map(mp.mpf,["3","0.07","0.13","0.11"])
    yy = list(map(mp.mpf,["0.03","0.12","0.2"]))
    eta = [mp.sqrt(r/3),-mp.j*mp.sqrt(2*r/3)]
    b,lp,lm,wp = mp_heavy(M,x,r,ld)
    ybar = (yy[0]**2+2*yy[1]**2)/3
    formula = -NC*x/(8*mp.pi**2)*((yy[0]**2+yy[1]**2-ybar)*(mp.log(b/M**2)-1)
                                               +wp*ybar*(mp.log(lp/M**2)-1))
    def full_heavy(h):
        mm = mp.matrix(6)
        for i in range(3): mm[i,i]=yy[i]*h
        mm[3,3]=ld*mp.sqrt(x);mm[3,4]=-eta[0];mm[3,5]=-eta[1]
        mm[4,0]=mp.sqrt(x);mm[5,1]=mp.sqrt(x);mm[4,4]=mm[5,5]=M
        vals = mp.eigsy(mm*mm.H,eigvals_only=True) if not any(mp.im(e) for e in eta) else mp.eighe(mm*mm.H,eigvals_only=True)
        return -NC/(16*mp.pi**2)*sum(z*z*(mp.log(z/M**2)-mp.mpf("1.5")) for z in [vals[4],vals[5]])
    # Avoid numerical eigenvalue differentiation below its convergence
    # scale: even finite differences at h=1e-9 and 5e-10, then Richardson.
    step = mp.mpf("1e-9")
    base = full_heavy(0)
    d1=(full_heavy(step)-base)/step**2
    d2=(full_heavy(step/2)-base)/(step/2)**2
    numerical=(4*d2-d1)/3
    error=abs(formula-numerical)
    assert error<mp.mpf("1e-35")
    return {"exact_heavy_Higgs_mass_coefficient":float(formula),
            "full_six_by_six_finite_difference":float(numerical),
            "absolute_error":float(error)}


def scalar_hessian_function():
    variables = sp.symbols("xr xi cr ci e1r e1i e2r e2i", real=True)
    f,w,u=sp.symbols("f w u",positive=True)
    X,chi,e1,e2=[variables[i]+sp.I*variables[i+1] for i in (0,2,4,6)]
    ab=lambda q:sp.expand(q*sp.conjugate(q))
    c=u*u/w
    V=(ab(X)-f*f)**2+(ab(chi)-w*w)**2+(ab(e1)-u*u)**2+(ab(e2)-u*u)**2
    V+=ab(e1*e1-c*chi)+ab(e2*e2+c*chi)
    point=dict(zip(variables,[f,0,w,0,u,0,0,-u]))
    H=sp.hessian(V,variables).subs(point)
    return sp.lambdify((f,w,u),H,"mpmath")


def hierarchy_benchmarks():
    mp.mp.dps=70
    mh=mp.mpf("374.5152576900933")
    rB=mp.mpf("5.619865660388614")
    btarget=mh*rB
    yy=list(map(mp.mpf,["7.462090719559042e-5","3.490076133471961e-4","0.01321"]))
    hessian=scalar_hessian_function()
    out=[]
    for M,eps in [(mp.mpf("1e10"),mp.mpf("1e-4")),
                  (mp.mpf("1e10"),mp.mpf("1e-3")),
                  (mp.mpf("1e5"),mp.mpf("0.1")),
                  (mp.mpf("1e6"),mp.mpf("0.05"))]:
        f=eps*M
        u0=btarget*mp.sqrt(1+eps*eps)/eps
        u=u0/mp.sqrt(1-2*u0*u0/M**2)
        ld=mh*mp.sqrt(1+2*u*u/M**2)/f
        # Work in MF units to make the Hessian numerically well conditioned.
        fx=f/M; ur=u/M; x=fx*fx; rho=2*ur*ur
        F=lambda xx,rr:mp_cw(mp.mpf(1),xx,rr,ld)
        Fx=mp.diff(lambda xx:F(xx,rho),x)
        Fr=mp.diff(lambda rr:F(x,rr),rho)
        Fxx=mp.diff(lambda xx:F(xx,rho),x,2)
        Frr=mp.diff(lambda rr:F(x,rr),rho,2)
        Fxr=mp.diff(lambda xx:mp.diff(lambda rr:F(xx,rr),rho),x)
        gx=mp.matrix([2*fx,0,0,0,0,0,0,0])
        gr=mp.matrix([0,0,0,0,2*ur,0,0,-2*ur])
        # Allowed CP'-even quadratic counterterms -Fx*x-Fr*rho keep the
        # target vevs. The remainder below is their full heavy-F Hessian.
        Htree=hessian(fx,mp.mpf(1),ur)
        deltaH=Fxx*gx*gx.T+Fxr*(gx*gr.T+gr*gx.T)+Frr*gr*gr.T
        Hren=Htree+deltaH
        eig=list(mp.eigsy(Hren,eigvals_only=True))
        nonzero=[z for z in eig if abs(z)>mp.mpf("1e-45")]
        assert len(nonzero)==6 and min(nonzero)>0
        gaugeA=mp.matrix([0,fx,0,4,0,2*ur,2*ur,0])
        gaugeT=mp.matrix([0,0,0,2,0,ur,ur,0])
        gauge_error=max(mp.norm(Hren*gaugeA),mp.norm(Hren*gaugeT))
        assert gauge_error<mp.mpf("1e-60")
        # If all six tree quartics are rescaled together by lambda, the
        # physical Hessian is lambda*Htree+deltaH. Positivity at lambda=.1
        # proves positivity for every .1 <= lambda <= 1 on this branch.
        low_eig=list(mp.eigsy(mp.mpf("0.1")*Htree+deltaH,eigvals_only=True))
        low_positive=[z for z in low_eig if abs(z)>mp.mpf("1e-45")]
        assert len(low_positive)==6 and min(low_positive)>0
        # Analytic exact H^dagger H coefficient, only the two heavy branches.
        bb,lp,lm,wp=mp_heavy(mp.mpf(1),x,rho,ld)
        yybare=[yy[0]*mp.sqrt(1+eps*eps),yy[1]*mp.sqrt(1+eps*eps)]
        ybar=sum(y*y for y in yybare)/2
        higgs=-NC*x/(8*mp.pi**2)*ybar*((mp.log(bb)-1)+wp*(mp.log(lp)-1))*M**2
        # Leading tree quality operator only, not a total quality bound.
        leading_quality=2*eps*u*u/(mp.mpf("2.4e18")*ld*f)
        out.append({
            "MF_GeV":float(M),"epsilon":float(eps),"X_vev_GeV":float(f),
            "eta_vev_each_GeV":float(u),"lambda_D":float(ld),
            "exact_heavy_F_delta_mX_squared_GeV2":float(Fx*M**2),
            "exact_heavy_F_delta_meta_squared_GeV2":float(Fr*M**2),
            "delta_mX_squared_over_f_squared":float(Fx/x),
            "delta_meta_squared_over_u_squared":float(Fr/(ur*ur)),
            "required_CP_even_quadratic_counterterm_X_GeV2":float(-Fx*M**2),
            "required_CP_even_quadratic_counterterm_eta_GeV2":float(-Fr*M**2),
            "exact_heavy_F_Higgs_mass_threshold_GeV2":float(higgs),
            "retuned_Hessian_positive_eigenvalues_in_Re_Im_coordinates_GeV2":[float(z*M*M) for z in nonzero],
            "retuned_Hessian_gauge_modes":2,
            "retuned_Hessian_gauge_residual_MF_units":float(gauge_error),
            "common_scalar_quartic_interval_with_positive_retuned_heavy_F_Hessian":[0.1,1.0],
            "minimum_Re_Im_Hessian_eigenvalue_at_common_quartic_0p1_GeV2":float(min(low_positive)*M*M),
            "leading_cross_flavor_dimension5_quality_scale_only":float(leading_quality),
            "scope":"Heavy-F potential only, lambda scalar couplings=1; not a full phenomenological or total-theta point",
        })
    return out


def gauge_checks():
    # Charges for left-handed Weyl fermions, including conjugate right fields;
    # charge products are independent of simultaneous conjugation signs.
    Q=sp.Rational
    fermions=[(18,Q(1,6),1,0),(9,Q(-2,3),-1,0),(9,Q(1,3),-1,0),
              (6,Q(-1,2),-3,0),(3,1,3,0),(3,0,3,0),
              (3,Q(-1,3),2,1),(3,Q(1,3),-1,-1),
              (3,Q(1,3),-2,-1),(3,Q(-1,3),1,1),
              (6,Q(-1,3),0,0),(6,Q(1,3),0,0)]
    scalars=[(2,Q(1,2),0,0),(1,0,1,0),(1,0,4,2),(2,0,2,1)]
    B=sp.zeros(3)
    for species,weight in [(fermions,Q(2,3)),(scalars,Q(1,3))]:
        for n,*q in species:
            vv=sp.Matrix(q)
            B+=weight*n*vv*vv.T
    assert B==sp.Matrix([[Q(155,18),12,Q(-8,3)],[12,Q(373,3),16],[Q(-8,3),16,10]])
    # Charge-normalized kinetic matrix Z obeys dZ/dln(mu)=-B/(8pi^2).
    # These are illustrative all-field/common-threshold RG boundary data,
    # not a precision threshold evolution or experimental constraint scan.
    mp.mp.dps=70
    Bm=mp.matrix([[mp.mpf(str(B[i,j].p))/int(B[i,j].q) for j in range(3)] for i in range(3)])
    qH=mp.matrix([mp.mpf("0.5"),0,0]);qX=mp.matrix([0,1,0])
    qc=mp.matrix([0,4,2]);qe=mp.matrix([0,2,1])
    answers=[]
    for M,eps,gnew in [(mp.mpf("1e10"),mp.mpf("1e-3"),mp.mpf("0.1")),
                       (mp.mpf("1e10"),mp.mpf("1e-3"),mp.mpf("3e-4")),
                       (mp.mpf("1e5"),mp.mpf("0.1"),mp.mpf("0.1")),
                       (mp.mpf("1e6"),mp.mpf("0.05"),mp.mpf("0.03"))]:
        gy=mp.mpf("0.35");L=mp.log(mp.mpf("2.4e18")/M)
        Z=mp.diag([1/gy**2,1/gnew**2,1/gnew**2])+Bm*L/(8*mp.pi**2)
        ev,U=mp.eigsy(Z)
        assert min(ev)>0
        C=U*mp.diag([1/mp.sqrt(z) for z in ev])*U.T
        vH,vX,vc,ve=[C*q for q in [qH,qX,qc,qe]]
        btarget=mp.mpf("374.5152576900933")*mp.mpf("5.619865660388614")
        u0=btarget*mp.sqrt(1+eps*eps)/eps
        u=u0/mp.sqrt(1-2*u0*u0/M**2)
        f=eps*M;rho=2*u*u
        MV2=2*f*f*vX*vX.T+2*M*M*vc*vc.T+2*rho*ve*ve.T
        masses,E=mp.eigsy(MV2)
        assert abs(masses[0]/masses[2])<mp.mpf("1e-60")
        mu2=masses[2]
        delta=mp.mpf(0)
        projections=[]
        for j in (1,2):
            proj=(vH.T*E[:,j])[0]
            projections.append(proj)
            delta+=3/(16*mp.pi**2)*masses[j]*proj**2*(mp.log(masses[j]/mu2)-mp.mpf(1)/3)
        # Pure-gauge additive beta coefficient of |H|^2|eta_a|^2.
        dot=(vH.T*ve)[0]
        beta=12*dot*dot/(16*mp.pi**2)
        mixing=[[Z[i,j]/mp.sqrt(Z[i,i]*Z[j,j]) for j in range(3)] for i in range(3)]
        answers.append({"MF_and_chi_vev_GeV":float(M),"epsilon":float(eps),
                        "UV_gY":float(gy),"UV_gA_equal_gT":float(gnew),
                        "UV_reference_GeV":2.4e18,"charge_normalized_log":float(L),
                        "canonical_kinetic_correlation_matrix":[[float(z) for z in row] for row in mixing],
                        "two_new_gauge_masses_GeV":[float(mp.sqrt(masses[j])) for j in (1,2)],
                        "Higgs_couplings_to_mass_eigenvectors":[float(z) for z in projections],
                        "gauge_CW_delta_mH_squared_GeV2_at_mu_heavy_vector":float(delta),
                        "pure_gauge_beta_H_eta":float(beta),
                        "scope":"Landau/MS potential with one-loop common-threshold kinetic running; no experimental viability assertion"})
    return {"one_loop_abelian_charge_matrix":[[str(z) for z in row] for row in B.tolist()],
            "RG_convention":"dZ_ab/dlog(mu)=-b_ab/(8pi^2), covariant derivative d-i q^T A",
            "examples":answers}


def main():
    result={"status":"One-radiative-order aligned renormalizable protection; exact specified heavy-F CW calculation; higher-loop physical theta unbounded",
            "symbolic":symbolic_checks(),"spectral_and_CP":spectral_and_CP_checks(),
            "charged_currents":charged_current_checks(),"Higgs_derivative":higgs_derivative_check(),
            "radial_and_retuned_vacuum":hierarchy_benchmarks(),"kinetic_mixing_and_gauge_hierarchy":gauge_checks()}
    data=json.dumps(result,indent=2)+"\n"
    (HERE/"uv_loop_results.json").write_text(data)
    print(data,end="")

if __name__=="__main__":
    main()
