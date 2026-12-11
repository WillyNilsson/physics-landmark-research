#!/usr/bin/env python3
"""Complete one-loop constant-background potential in background R_xi, xi=1.

The output is a specified-gauge curvature spectrum, NOT a pole spectrum.
All scalar, vector/longitudinal/ghost and colored-fermion eigenvalues are kept.
The numerical derivatives are repeated at smaller steps and Richardson improved.
"""
from __future__ import annotations
import json
from pathlib import Path
import time
import mpmath as mp
import sympy as sp

HERE=Path(__file__).resolve().parent
mp.mp.dps=55


class Model:
    labels=["Hplus_re","Hplus_im","H0_re","H0_im","X_re","X_im",
            "chi_re","chi_im","eta1_re","eta1_im","eta2_re","eta2_im"]
    even=[2,4,6,8,11]
    odd=[7,9,10]
    pairs=[(0,1),(2,3),(4,5),(6,7),(8,9),(10,11)]
    # Five independently adjustable modulus-squared masses.
    radial_groups=[(0,1,2,3),(4,5),(6,7),(8,9),(10,11)]

    def __init__(self, common_quartic="0.5", higgs_quartic=None):
        M=mp.mpf
        self.scale=M("100000")
        self.eps=M(".1")
        self.vsm=M(246)/self.scale
        self.vh=self.vsm/mp.sqrt(2)
        target=M("374.5152576900933")/self.scale
        br=M("5.619865660388614")*target
        u0=br*mp.sqrt(1+self.eps**2)/self.eps
        self.u=u0/mp.sqrt(1-2*u0*u0)
        self.f=self.eps
        self.w=M(1)
        self.ld=target*mp.sqrt(1+2*self.u**2)/self.f
        self.le=M(1)
        self.lam=M(common_quartic)
        self.lh=(M(125)/self.scale)**2/(2*self.vsm**2) if higgs_quartic is None else M(higgs_quartic)
        self.mu=M(1)
        self.yu=[M("5.84e-6"),M("0.00295"),M("0.8242")]
        self.yd=[M("7.462090719559042e-5")*mp.sqrt(1+self.eps**2),
                 M("3.490076133471961e-4")*mp.sqrt(1+self.eps**2),M(".01321")]
        self.ye=[M("2.94e-6"),M("6.07e-4"),M(".0102")]
        self.g2=M(".65")
        self.gy=M(".36");self.ga=M(".1");self.gt=M(".1")
        # Nonzero real kinetic mixing is a renormalized boundary condition.
        self.K=mp.matrix([[1,M(".02"),M("-.005")],
                          [M(".02"),1,M(".01")],[M("-.005"),M(".01"),1]])
        diag=mp.diag([1/self.gy,1/self.ga,1/self.gt])
        self.Z=diag*self.K*diag
        ev,U=mp.eigsy(self.Z)
        self.C=U*mp.diag([1/mp.sqrt(x) for x in ev])*U.T
        self.point=mp.matrix([0,0,self.vsm,0,mp.sqrt(2)*self.f,0,
                              mp.sqrt(2)*self.w,0,mp.sqrt(2)*self.u,0,0,-mp.sqrt(2)*self.u])
        self.generators=self.make_generators()
        self.make_scalar_functions()
        self.cache={}

    def make_generators(self):
        # Real antisymmetric generators acting on canonical interleaved Re/Im.
        pauli=[mp.matrix([[0,1],[1,0]])/2,
               mp.matrix([[0,-mp.j],[mp.j,0]])/2,
               mp.matrix([[1,0],[0,-1]])/2]
        generators=[]
        for T in pauli:
            R=mp.matrix(12)
            for i in range(2):
                for j in range(2):
                    R[2*i,2*j]=-self.g2*mp.im(T[i,j])
                    R[2*i,2*j+1]=-self.g2*mp.re(T[i,j])
                    R[2*i+1,2*j]=self.g2*mp.re(T[i,j])
                    R[2*i+1,2*j+1]=-self.g2*mp.im(T[i,j])
            generators.append(R)
        charges=[mp.matrix([mp.mpf(".5"),0,0])]*2+[
            mp.matrix([0,1,0]),mp.matrix([0,4,2]),
            mp.matrix([0,2,1]),mp.matrix([0,2,1])]
        for a in range(3):
            R=mp.matrix(12)
            for i,q in enumerate(charges):
                val=(self.C*q)[a]
                R[2*i,2*i+1]=-val
                R[2*i+1,2*i]=val
            generators.append(R)
        assert all(mp.norm(R+R.T)==0 for R in generators)
        return generators

    def make_scalar_functions(self):
        q=sp.symbols("q0:12",real=True)
        f,w,u,vs,lam,lh=sp.symbols("f w u vs lam lh",positive=True)
        c=u*u/w
        complex_field=lambda i:(q[i]+sp.I*q[i+1])/sp.sqrt(2)
        ab=lambda a:sp.expand(a*sp.conjugate(a))
        hp,h0,X,chi,e1,e2=[complex_field(i) for i in (0,2,4,6,8,10)]
        z=ab(hp)+ab(h0)
        V=lh*(z-vs*vs/2)**2
        V+=lam*((ab(X)-f*f)**2+(ab(chi)-w*w)**2+
                (ab(e1)-u*u)**2+(ab(e2)-u*u)**2+
                ab(e1*e1-c*chi)+ab(e2*e2+c*chi))
        self.V0poly=V
        hess=sp.hessian(V,q)
        # The elementary gauge Ward identity is checked symbolically for the
        # four singlet U(1) phase rotations and electroweak invariant z.
        for charge in ([0,0,1,4,2,2],[0,0,0,2,1,1],[1,1,0,0,0,0]):
            ward=sum(charge[i]*(-q[2*i+1]*sp.diff(V,q[2*i])+q[2*i]*sp.diff(V,q[2*i+1]))
                     for i in range(6))
            assert sp.expand(ward)==0
        args=tuple(q)+(f,w,u,vs,lam,lh)
        self.hessian_func=sp.lambdify(args,hess,"mpmath",cse=True)
        self.potential_func=sp.lambdify(args,V,"mpmath",cse=True)

    def tree_hessian(self,p):
        return self.hessian_func(*list(p),self.f,self.w,self.u,self.vsm,self.lam,self.lh)

    def tree_potential(self,p):
        return self.potential_func(*list(p),self.f,self.w,self.u,self.vsm,self.lam,self.lh)

    def gamma(self,p):
        G=mp.matrix(12,6)
        for j,R in enumerate(self.generators):
            G[:,j]=R*p
        return G

    def squared_mass_matrices(self,p):
        G=self.gamma(p)
        z=sum(p[i]**2 for i in range(4))/2
        h=mp.sqrt(z)
        X=(p[4]+mp.j*p[5])/mp.sqrt(2)
        eta=[(p[8]+mp.j*p[9])/mp.sqrt(2),(p[10]+mp.j*p[11])/mp.sqrt(2)]
        md=mp.matrix(6)
        for i in range(3):md[i,i]=self.yd[i]*h
        md[3,3]=self.ld*X
        md[3,4]=-eta[0];md[3,5]=-eta[1]
        md[4,0]=mp.conj(X);md[5,1]=mp.conj(X);md[4,4]=md[5,5]=1
        return {"scalars":self.tree_hessian(p)+G*G.T,"vectors":G.T*G,
                "down":md*md.H,"up":mp.diag([y*y*z for y in self.yu]),
                "exotic_E":mp.diag([self.le**2*abs(X)**2]),
                "charged_leptons":mp.diag([y*y*z for y in self.ye])}

    def squared_spectra(self,p):
        return {key:list(mp.eighe(A,eigvals_only=True))
                for key,A in self.squared_mass_matrices(p).items()}

    def F(self,x,const):
        # The exactly massless unbroken vector is identically zero for all
        # constant backgrounds considered; discard only roundoff at 55 digits.
        if abs(x)<mp.mpf("1e-43"):return mp.mpf(0)
        if x<=0:raise ValueError("Nonpositive fluctuation mass: "+str(x))
        return x*x*(mp.log(x/self.mu**2)-const)

    def loop_parts(self,p):
        key=tuple(mp.nstr(v,60) for v in p)
        if key in self.cache:return self.cache[key]
        s=self.squared_spectra(p)
        Fs=lambda x:self.F(x,mp.mpf("1.5"))
        Fv=lambda x:self.F(x,mp.mpf(5)/6)
        norm=1/(64*mp.pi**2)
        out={
            "scalars":norm*sum(Fs(x) for x in s["scalars"]),
            "vectors_transverse":norm*3*sum(Fv(x) for x in s["vectors"]),
            "longitudinal_ghost":-norm*sum(Fs(x) for x in s["vectors"]),
            "down_light_D_F":-norm*12*sum(Fs(x) for x in s["down"]),
            "up":-norm*12*sum(Fs(x) for x in s["up"]),
            "exotic_E":-norm*12*sum(Fs(x) for x in s["exotic_E"]),
            "charged_leptons":-norm*4*sum(Fs(x) for x in s["charged_leptons"]),
        }
        out["total"]=sum(out.values())
        self.cache[key]=out
        return out


def derivatives(model,step):
    p=model.point
    names=list(model.loop_parts(p))
    f0=model.loop_parts(p)
    grad={name:mp.matrix(12,1) for name in names}
    hess={name:mp.matrix(12) for name in names}
    active=model.even+model.odd
    for i in active:
        pp=p.copy();pm=p.copy();pp[i]+=step;pm[i]-=step
        fp,fm=model.loop_parts(pp),model.loop_parts(pm)
        for name in names:
            grad[name][i]=(fp[name]-fm[name])/(2*step)
            hess[name][i,i]=(fp[name]+fm[name]-2*f0[name])/step**2
    # CP' forbids even/odd mixing; exact H†H and X-phase invariance supply
    # the remaining entries below. All fluctuations still run in the loops.
    for block in (model.even,model.odd):
        for n,i in enumerate(block):
            for j in block[n+1:]:
                values=[]
                for si,sj in [(1,1),(1,-1),(-1,1),(-1,-1)]:
                    q=p.copy();q[i]+=si*step;q[j]+=sj*step
                    values.append(model.loop_parts(q))
                for name in names:
                    val=(values[0][name]-values[1][name]-values[2][name]+values[3][name])/(4*step**2)
                    hess[name][i,j]=hess[name][j,i]=val
    # Exact angular dependence: potential depends on H only through H†H,
    # and is independent of the phase of X. These entries are not set to
    # zero until the corresponding finite tadpole counterterms are added.
    for name in names:
        for j in (0,1,3):hess[name][j,j]=grad[name][2]/p[2]
        hess[name][5,5]=grad[name][4]/p[4]
    return grad,hess


def richardson(a,b):
    return {name:(4*b[name]-a[name])/3 for name in a}


def spectral_derivatives(model):
    """Independent trace-Frechet derivatives, including repeated eigenvalues.

    On the active neutral-coordinate slice every squared-mass matrix is
    exactly quadratic in fields. Matrix finite differences therefore recover
    its first/second derivatives without truncation; only mp roundoff remains.
    The logarithmic spectral function is differentiated analytically.
    """
    p=model.point
    active=model.even+model.odd
    step=mp.mpf("1e-4")
    A0=model.squared_mass_matrices(p)
    Ai={};Aij={}
    for i in active:
        pp=p.copy();pm=p.copy();pp[i]+=step;pm[i]-=step
        ap,am=model.squared_mass_matrices(pp),model.squared_mass_matrices(pm)
        Ai[i]={key:(ap[key]-am[key])/(2*step) for key in A0}
        Aij[i,i]={key:(ap[key]+am[key]-2*A0[key])/step**2 for key in A0}
    for block in (model.even,model.odd):
        for n,i in enumerate(block):
            for j in block[n+1:]:
                values=[]
                for si,sj in [(1,1),(1,-1),(-1,1),(-1,-1)]:
                    q=p.copy();q[i]+=si*step;q[j]+=sj*step
                    values.append(model.squared_mass_matrices(q))
                Aij[i,j]={key:(values[0][key]-values[1][key]-values[2][key]+values[3][key])/(4*step**2)
                          for key in A0}
    eig={key:mp.eighe(A) for key,A in A0.items()}
    specs=[("scalars","scalars",1,mp.mpf("1.5")),
           ("vectors_transverse","vectors",3,mp.mpf(5)/6),
           ("longitudinal_ghost","vectors",-1,mp.mpf("1.5")),
           ("down_light_D_F","down",-12,mp.mpf("1.5")),
           ("up","up",-12,mp.mpf("1.5")),
           ("exotic_E","exotic_E",-12,mp.mpf("1.5")),
           ("charged_leptons","charged_leptons",-4,mp.mpf("1.5"))]
    grad={};hess={}
    for name,key,weight,const in specs:
        vals,U=eig[key]
        n=len(vals)
        def fp(x):
            return mp.mpf(0) if abs(x)<mp.mpf("1e-43") else 2*x*(mp.log(x/model.mu**2)-const+mp.mpf(".5"))
        def fpp(x):
            # The photon eigenvalue is identically zero on this slice and
            # has zero first derivative. Its zero-zero term is exactly absent.
            return mp.mpf(0) if abs(x)<mp.mpf("1e-43") else 2*mp.log(x/model.mu**2)-2*const+3
        prime=[fp(x) for x in vals]
        DD=mp.matrix(n)
        for a in range(n):
            for b in range(n):
                DD[a,b]=fpp((vals[a]+vals[b])/2) if abs(vals[a]-vals[b])<mp.mpf("1e-35") else (prime[a]-prime[b])/(vals[a]-vals[b])
        rot={i:U.H*Ai[i][key]*U for i in active}
        gn=mp.matrix(12,1);hn=mp.matrix(12)
        norm=weight/(64*mp.pi**2)
        for i in active:
            gn[i]=norm*mp.re(sum(prime[a]*rot[i][a,a] for a in range(n)))
        for i,j in Aij:
            rij=U.H*Aij[i,j][key]*U
            val=sum(prime[a]*rij[a,a] for a in range(n))
            val+=sum(DD[a,b]*rot[i][a,b]*rot[j][b,a] for a in range(n) for b in range(n))
            hn[i,j]=hn[j,i]=norm*mp.re(val)
        for j in (0,1,3):hn[j,j]=gn[2]/p[2]
        hn[5,5]=gn[4]/p[4]
        grad[name]=gn;hess[name]=hn
    grad["total"]=sum(grad.values(),mp.matrix(12,1))
    hess["total"]=sum(hess.values(),mp.matrix(12))
    return grad,hess


def gauge_and_CP_checks(model):
    p=model.point
    base=model.squared_spectra(p)
    # An abelian rotation and a real SU2 rotation, both away from the chosen
    # representative. The spectrum itself, not just its trace, must agree.
    U=mp.expm(mp.mpf(".17")*model.generators[4]+mp.mpf(".23")*model.generators[3])
    U=mp.expm(mp.mpf(".19")*model.generators[1])*U
    moved=model.squared_spectra(U*p)
    err=max(abs(x-y) for key in base for x,y in zip(base[key],moved[key]))
    assert err<mp.mpf("1e-45"),err
    cp=mp.diag([1,-1,1,-1,1,-1,1,-1,1,-1,-1,1])
    q=p.copy()
    for i in range(12):q[i]+=mp.mpf(i+1)*mp.mpf("1e-7")
    cv1=model.loop_parts(q)["total"]
    cv2=model.loop_parts(cp*q)["total"]
    assert abs(cv1-cv2)<mp.mpf("1e-43")
    # At tree stationary point internal scalar Goldstones must have the
    # vector masses and the longitudinal/ghost/scalar Goldstones cancel.
    HT=model.tree_hessian(p);G=model.gamma(p)
    assert mp.norm(HT*G)<mp.mpf("1e-45")
    ev=list(mp.eigsy(HT,eigvals_only=True))
    phy=[x for x in ev if abs(x)>mp.mpf("1e-40")]
    assert len(phy)==7 and min(phy)>0
    full=sorted(base["scalars"])
    expected=sorted(phy+[x for x in base["vectors"] if abs(x)>mp.mpf("1e-40")])
    assert len(full)==len(expected)==12
    gold_err=max(abs(x-y) for x,y in zip(full,expected))
    assert gold_err<mp.mpf("1e-43")
    return {"gauge_transformed_spectral_max_error_MF2":float(err),
            "CP_prime_potential_error_MF4":float(abs(cv1-cv2)),
            "tree_Goldstone_vector_mass_pairing_error_MF2":float(gold_err)}


def main():
    model=Model()
    start=time.time()
    checks=gauge_and_CP_checks(model)
    print("Gauge/CP/internal-Goldstone checks passed",flush=True)
    steps=[mp.mpf("2e-6"),mp.mpf("1e-6"),mp.mpf("5e-7")]
    raw=[]
    for step in steps:
        raw.append(derivatives(model,step))
        print("derivatives",mp.nstr(step),len(model.cache),"elapsed",round(time.time()-start,1),flush=True)
    grad1=richardson(raw[0][0],raw[1][0]);grad2=richardson(raw[1][0],raw[2][0])
    hess1=richardson(raw[0][1],raw[1][1]);hess2=richardson(raw[1][1],raw[2][1])
    # Promote the independently differentiated spectral trace as the final
    # value; retain potential finite-difference convergence as a cross-check.
    sg,sh=spectral_derivatives(model)
    frechet_hessian_error=mp.norm(sh["total"]-hess2["total"])
    frechet_gradient_error=mp.norm(sg["total"]-grad2["total"])
    assert frechet_hessian_error<mp.mpf("1e-8")
    grad2,hess2=sg,sh
    p=model.point
    ct=mp.matrix(12)
    tadpole_coeff=[]
    for i,group in zip(model.even,model.radial_groups):
        delta=-grad2["total"][i]/p[i]
        tadpole_coeff.append(delta)
        for j in group:ct[j,j]=delta
    HT=model.tree_hessian(p)
    HR=HT+hess2["total"]+ct
    HR1=HT+hess1["total"]
    for i,group in zip(model.even,model.radial_groups):
        delta=-grad1["total"][i]/p[i]
        for j in group:HR1[j,j]+=delta
    before=list(mp.eigsy(HR,eigvals_only=True))
    # Optional finite condition: retain the input 125-GeV H-radial curvature
    # entry. This is a declared curvature renormalization condition, not an
    # on-shell pole-mass condition. The portal mixing is NOT subtracted.
    delta_lh=-(HR[2,2]-HT[2,2])/(2*model.vsm**2)
    HR[2,2]+=2*delta_lh*model.vsm**2
    delta_lh1=-(HR1[2,2]-HT[2,2])/(2*model.vsm**2)
    HR1[2,2]+=2*delta_lh1*model.vsm**2
    ev,U=mp.eigsy(HR)
    G=model.gamma(p)
    gauge_res=mp.norm(HR*G)
    err=mp.norm(HR-HR1)
    print("delta_lambda_H",delta_lh,"gauge residual",gauge_res,"Hessian convergence",err,flush=True)
    # Gauge zeros are checked before projection, then projected for stable
    # reporting. They are not mistaken for extra negative physical modes.
    physical=[(i,x) for i,x in enumerate(ev) if abs(x)>mp.mpf("1e-8")]
    assert len(physical)==7 and min(x for i,x in physical)>0,(ev,gauge_res)
    assert gauge_res<mp.mpf("1e-9"),gauge_res
    assert err<mp.mpf("1e-8"),err
    tree_values,tree_vectors=mp.eigsy(HT)
    tree_indices=[i for i,x in enumerate(tree_values) if x>mp.mpf("1e-8")]
    assert len(tree_indices)==7
    R=mp.matrix(12,7)
    for k,i in enumerate(tree_indices):R[:,k]=tree_vectors[:,i]
    invroot=mp.diag([1/mp.sqrt(tree_values[i]) for i in tree_indices])
    relative=invroot*R.T*(HR-HT)*R*invroot
    relative_eigen=list(mp.eigsy(relative,eigvals_only=True))
    assert max(abs(x) for x in relative_eigen)<mp.mpf(".3")
    spectra=model.squared_spectra(p)
    values=lambda a:[float(x*model.scale**2) for x in a]
    roots=lambda a:[0.0 if abs(x)<mp.mpf("1e-43") else float(mp.sqrt(x)*model.scale) for x in a]
    portal=[]
    for i in [4,6,8,11]:
        # V contains gamma_i s_i H†H -> H-radial/s_i Hessian=vsm*gamma_i.
        portal.append(float(HR[2,i]*model.scale/model.vsm))
    result={
        "status":"Complete specified-background one-loop potential and local curvature spectrum; not pole masses or total theta",
        "gauge":"background-field R_xi, xi=1, field-dependent gauge fixing",
        "scheme":"MSbar loop functions at mu=MF plus five finite modulus-squared tadpole conditions and a finite H-radial curvature condition",
        "parameters":{"MF_GeV":float(model.scale),"epsilon":float(model.eps),
                      "f_GeV":float(model.f*model.scale),"w_GeV":float(model.w*model.scale),
                      "u_GeV":float(model.u*model.scale),"lambda_D":float(model.ld),"lambda_E":1,
                      "common_singlet_quartics":float(model.lam),"lambda_H_tree":float(model.lh),
                      "g2":float(model.g2),"gY":float(model.gy),"gA":float(model.ga),"gT":float(model.gt),
                      "kinetic_matrix":[[float(model.K[i,j]) for j in range(3)] for i in range(3)],
                      "charged_lepton_Yukawas":[float(x) for x in model.ye],
                      "up_Yukawa_singular_values":[float(x) for x in model.yu],
                      "down_Yukawa_diagonal":[float(x) for x in model.yd],
                      "neutrino_Yukawa":"zero in this specified model",
                      "tree_Higgs_portals":"zero at the displayed matching scale; loop effects included in the determinant"},
        "input_scope":"Explicit common-scale boundary values copied/continued from prior benchmark; no RG-improved experimental refit",
        "checks":checks,
        "tadpole_mass_counterterms_GeV2":dict(zip(["H","X","chi","eta1","eta2"],values(tadpole_coeff))),
        "finite_delta_lambda_H_curvature_condition":float(delta_lh),
        "tree_plus_finite_delta_lambda_H":float(model.lh+delta_lh),
        "unsubtracted_H_radial_curvature_GeV2":float((HT[2,2]-2*delta_lh*model.vsm**2)*model.scale**2),
        "curvature_mass_squares_GeV2":[float(x*model.scale**2) for i,x in physical],
        "curvature_mass_roots_GeV":[float(mp.sqrt(x)*model.scale) for i,x in physical],
        "tree_physical_scalar_mass_roots_GeV":[float(mp.sqrt(tree_values[i])*model.scale) for i in tree_indices],
        "relative_retuned_loop_Hessian_eigenvalues":list(map(float,relative_eigen)),
        "relative_retuned_loop_Hessian_operator_norm":float(max(abs(x) for x in relative_eigen)),
        "curvature_eigenvectors":[[float(U[j,i]) for j in range(12)] for i,x in physical],
        "coordinate_order":model.labels,
        "gauge_zero_mode_residual_MF_units":float(gauge_res),
        "Richardson_Hessian_difference_MF2":float(err),
        "spectral_Frechet_vs_potential_Hessian_difference_MF2":float(frechet_hessian_error),
        "spectral_Frechet_vs_potential_gradient_difference_MF3":float(frechet_gradient_error),
        "internal_scalar_mass_roots_GeV":roots(spectra["scalars"]),
        "vector_mass_roots_GeV":roots(spectra["vectors"]),
        "down_mass_roots_GeV":roots(spectra["down"]),
        "exotic_E_mass_roots_GeV":roots(spectra["exotic_E"]),
        "up_mass_roots_GeV":roots(spectra["up"]),
        "portal_from_Hessian_gamma_in_X_chi_eta1_eta2_CP_even_coordinates_GeV":portal,
        "sector_tadpole_mass_coefficients_GeV2":{
            name:{lab:float(grad2[name][i]/p[i]*model.scale**2)
                  for lab,i in zip(["H","X","chi","eta1","eta2"],model.even)}
            for name in grad2 if name!="total"},
        "loop_potential_parts_GeV4":{k:float(v*model.scale**4) for k,v in model.loop_parts(p).items()},
    }
    (HERE/"spectrum_results.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2),flush=True)


if __name__=="__main__":main()
