#!/usr/bin/env python3
"""Certified first-order direct scalar-quality insertion at the reference point.

Uses the full Banno et al. 2311.07817v2 kernel, not the mass-phase kernel.
Fermion masses/vertices and the reference scalar matrix are held fixed.
The quality-deformed vacuum and its vertex/mass changes are NOT covered.
"""
from fractions import Fraction as F
import hashlib
import json
import math
from pathlib import Path
import sys
import sympy as sp

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
import verify_quality_in_loop as c
p=c.prior
q=c.quality


def imm(A,B):
    return [[sum((p.asI(A[i][k])*B[k][j] for k in range(len(B))),p.I(0))
             for j in range(len(B[0]))] for i in range(len(A))]


def spectral_vectors(A):
    """Eigenvector enclosure from exact residual and separated eigenvalues.

    Absolute matrix-vector errors are sufficient here. Unlike the vacuum
    theorem, this audit may use the nonzero fermion eigenvalue gaps.
    """
    n=len(A);mid=p.midmat(A)
    vals,um=p.mp.eigsy(p.mp_matrix(mid))
    lam=[F(p.mp.nstr(x,72)) for x in vals]
    U=[[F(p.mp.nstr(um[i,j],72)) for j in range(n)] for i in range(n)]
    UT=p.transpose(U)
    eps=p.fro(p.add(p.mm(UT,U),p.sm(-1,p.eye(n))))
    assert eps<F(1,100)
    D=p.zmat(n)
    for i,x in enumerate(lam):D[i][i]=x
    err=p.fro(p.add(mid,p.sm(-1,p.mm(p.mm(U,D),UT))))+p.errmat(A)+3*eps*p.fro(D)
    gap=min(lam[i+1]-lam[i] for i in range(n-1))
    assert 4*err<gap and min(lam)>err
    # Polar Q is within eps of U. For the true eigenvector near lambda_i,
    # sin(angle)<=err/(gap-err); 4err/gap bounds its signed distance to q_i.
    vector_error=p.sqrup(F(n))*(4*err/gap+eps)
    lower=[p.sqrt_pair(x-err,72)[0] for x in lam]
    upper=[p.sqrt_pair(x+err,72)[1] for x in lam]
    return U,lower,upper,vector_error,dict(residual=err,gap=gap,orthogonality_error=eps,
                                        eigenvector_Frobenius_error=vector_error)


def yukawa_sum():
    r=lambda x:sp.Rational(x)
    f=r(p.f0);u=sp.sqrt(r(p.U2));d=sp.sqrt(r(p.MD2))
    m1,m2=[r(y)*sp.sqrt(r(p.H2*(1+p.f0*p.f0))) for y in
           [F('7.462090719559042e-5'),F('3.490076133471961e-4')]]
    M=sp.Matrix([[m1,0,0,0,0],[0,m2,0,0,0],[0,0,d,-u,-u],
                 [f,0,0,1,0],[0,f,0,0,1]])
    def interval(A):return [[p.eval_expr(sp.simplify(A[i,j])) for j in range(A.cols)] for i in range(A.rows)]
    L,lo,hi,errL,metaL=spectral_vectors(interval(M*M.T))
    R,_,_,errR,metaR=spectral_vectors(interval(M.T*M))
    v=sp.sqrt(r(2*p.H2))
    ch=sp.diag(1,1,0,0,0)*M/v
    xp=sp.zeros(5);xm=sp.zeros(5)
    xp[2,2]=xm[2,2]=d/(sp.sqrt(2)*f)
    xp[3,0]=xp[4,1]=1/sp.sqrt(2)
    xm[3,0]=xm[4,1]=-1/sp.sqrt(2)
    # Global factors i on odd vertices do not change entrywise magnitudes.
    eta1=sp.zeros(5);eta1[2,3]=1/sp.sqrt(2)
    eta2=sp.zeros(5);eta2[2,4]=1/sp.sqrt(2)
    vertices=[ch,xp,xm,eta1,eta1,eta2,eta2]
    magnitudes=[]
    for C in vertices:
        CI=interval(C);mid=p.midmat(CI)
        approx=p.mm(p.mm(p.transpose(L),mid),R)
        error=p.errmat(CI)+p.fro(mid)*(errL*(1+metaR['orthogonality_error'])+errR)
        magnitudes.append([[abs(x)+error for x in row] for row in approx])
    norm=[[p.sqrup(sum(C[i][j]**2 for C in magnitudes)) for j in range(5)] for i in range(5)]
    total=sum((hi[j]/lo[i]+hi[i]/lo[j])*norm[i][j]*norm[j][i] for i in range(5) for j in range(5))
    # The independent exotic colored Dirac fermion has two X vertices of
    # magnitude1/sqrt2 at delta=1. Its norm squared is1 and its mass ratio2.
    total+=2
    return p.up(total,35),dict(left=metaL,right=metaR,down_dimension=5,
                              exotic_contribution=2,vertex_count=7)


def effective_CP_odd_envelope(records,meta):
    f=q.F0/c.DELTA;w=q.MF/c.DELTA;u2=q.U2/c.DELTA**2
    square=[2*q.H2]*4+[2*f*f]*2+[2*w*w]*2+[2*u2]*4
    ds=[q.sqrt_interval(x)[0]/c.SCALE for x in square]
    even=[2,4,6,8,11];odd=[5,7,9,10]
    E=c.zero()
    for record in records:
        ns=sum(record['operator']['powers'])
        for a in even:
            for b in odd:
                rs=int(a>=4)+int(b>=4)
                exponent=2*rs-ns
                # The two scalar endpoint Yukawas supply one delta per
                # singlet leg. A0 commutes with this endpoint rescaling.
                scale=c.DELTA**(rs-max(exponent,0))/(ds[a]*ds[b])
                poly=record['hessian_polynomials'][a][b]
                value=scale*sum(abs(v)*math.prod(c.R[k]**power[k] for k in range(7))
                                for power,v in poly.items())
                E[a][b]+=value;E[b][a]+=value
    # The existing all-degree tail is already uniform in delta. Endpoint
    # Yukawa rescalings have norm<=1, so it remains a valid conservative bound.
    tailds=[ds[i]*(c.DELTA if i>=4 else 1) for i in range(12)]
    for a in even:
        for b in odd:
            value=meta['tail_derivative_bounds'][2]/(tailds[a]*tailds[b])
            E[a][b]+=value;E[b][a]+=value
    return [[p.up(x) for x in row] for row in E]


def relative_envelope(A,E):
    mid=p.mp_matrix(p.midmat(A));lam,U=p.mp.eigsy(mid)
    root=U*p.mp.diag([1/p.mp.sqrt(x) for x in lam])*U.T
    T=[[F(p.mp.nstr(root[i,j],72)) for j in range(12)] for i in range(12)]
    B=imm(imm(p.transpose(T),A),T)
    error=p.froI([[B[i][j]-int(i==j) for j in range(12)] for i in range(12)])
    assert error<F(1,10**10)
    absT=[[abs(x) for x in row] for row in T]
    transformed=p.mm(p.mm(p.transpose(absT),E),absT)
    upper=p.fro(transformed)
    relative=p.up(upper/(1-error),35)
    return relative,dict(congruence_identity_error=error,transformed_Frobenius_upper=upper)


def identities():
    m1,m2,d,f,u,Fm,v,z=sp.symbols('m1 m2 d f u F v z',positive=True)
    M=sp.Matrix([[m1,0,0,0,0],[0,m2,0,0,0],[0,0,d,-u,-u],
                 [f,0,0,Fm,0],[0,f,0,0,Fm]])
    H=M*M.T;X=sp.zeros(5);X[2,2]=d;X[3,0]=X[4,1]=f
    Q=sp.diag(1,1,0,0,0);CH=Q*M/v
    for j in range(2):
        C=sp.zeros(5);C[2,3+j]=1
        Jx=(X*M.inv()*C+C*M.inv()*X)*M.T
        assert all(sp.cancel(x)==0 for x in Jx-C*H/Fm)
        Jh=(CH*M.inv()*C+C*M.inv()*CH)*M.T
        P=sp.zeros(5);P[2,2]=1
        expected=-C*H/(Fm*v)-u*P/v+Fm*C/v
        assert all(sp.cancel(x)==0 for x in Jh-expected)
        mj=[m1,m2][j]
        Rfd,Rdd=sp.symbols('Rfd Rdd',real=True)
        relation=(Fm*Fm+z+f*f*z/(mj*mj+z))*Rfd-u*Fm*Rdd
        residual=(z+Fm*Fm)*Rfd/(Fm*v)-u*Rdd/v+f*f*z*Rfd/(Fm*v*(mj*mj+z))
        assert sp.cancel(residual-relation/(Fm*v))==0
    # Full-kernel Schwinger numerator: the I22+I31+I13 derivative combination.
    a,b,w=sp.symbols('a b w',positive=True)
    assert sp.expand(w*a*b+w*a*a/2+w*b*b/2-w*(a+b)**2/2)==0
    return dict(X_eta_inverse_mass_trace_identity=True,H_eta_Schur_trace_identity=True,
                full_kernel_Schwinger_numerator_identity=True,
                direct_kernel_derivative_bound='abs(s*dK/ds)<=2*(1/x+1/y)')


def main():
    p.mp.mp.dps=90
    algebra=identities()
    _,_,_,meta,records=c.full_quality_hessians(return_operators=True)
    E=effective_CP_odd_envelope(records,meta)
    sectors=p.build_sectors();A=c.block_coefficients(sectors)[0]
    relative,relative_meta=relative_envelope(A,E)
    vertices,vertex_meta=yukawa_sum()
    # Same exact rational upper loop factor as the frozen certificate.
    theta=p.up(relative*vertices/(8*F(314,100)**2),35)
    assert relative<F(102818,10**16)
    assert vertices<F(332502,1000)
    assert theta<F(435,10**13)
    result=dict(status='Certified first-order explicit scalar-potential insertion in the full direct-theta kernel at the fixed aligned reference background',
        uniform_delta_interval=[.1,1.],relative_CP_odd_effective_scalar_bound=relative,
        Yukawa_mass_ratio_sum_upper=vertices,first_order_direct_theta_bound=theta,
        certified_decimal_upper='4.35e-11',
        exact_rational_certificate=dict(relative_bound=str(relative),Yukawa_sum=str(vertices),theta_upper=str(theta),
                                         comparison_upper=str(F(435,10**13)),all_acceptance_comparisons_exact=True),
        matrix_congruence=relative_meta,fermion_spectral_enclosures=vertex_meta,identities=algebra,
        kernel='Banno et al.2311.07817v2 Eq3.28: K=I_(2;2)+barI_(3;1)+barI_(1;3)',
        scope='First order in the scalar-potential quality Hessian with aligned reference scalar matrix, fermion masses and Yukawa vertices held fixed. Includes all scalar-potential quality degrees and independent coefficient signs. Does not include quality-induced vacuum or vertex/mass deformation, higher orders in the insertion, fermionic quality operators, or total theta.',
        sources_sha256={str(x.relative_to(c.ROOT)):hashlib.sha256(x.read_bytes()).hexdigest()
                       for x in [Path(__file__),Path(c.__file__),Path(p.__file__)]})
    (HERE/'reference_scalar_theta_results.json').write_text(json.dumps(p.jsonable(result),indent=2)+'\n')
    print(json.dumps(p.jsonable(dict(relative=relative,Yukawa_sum=vertices,theta=theta)),indent=2))


if __name__=='__main__':main()
