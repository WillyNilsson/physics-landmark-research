#!/usr/bin/env python3
"""Finite-radius certificate for the declared one-loop potential plus classical quality.

Every acceptance comparison uses fractions and explicit log/sqrt enclosures.
The eigenvectors are only proposals; rational residual tests certify them.
Quality terms are outside the one-loop fluctuation determinant in this truncation.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction as F
import importlib.util
import hashlib
import json
import math
from pathlib import Path
import sys
import mpmath as mp
import sympy as sp
from quality_envelope import quality_over_envelope

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
mp.mp.dps=85
sys.set_int_max_str_digits(0)
N=7
ZERO=(F(0),)*N
TARGET=(1,1,1,1,0,0,-1)
SCALE=F(100000)
H2=F(246**2,2)/SCALE**2
MF=F(1); f0=F(1,10); w0=F(1)
MHAT=F('374.5152576900933')/SCALE
RATIO=F('5.619865660388614')
U02=(RATIO*MHAT)**2*(1+f0*f0)/(f0*f0)
U2=U02/(1-2*U02)
MD2=MHAT*MHAT*(1+2*U2)
LAM=F(1,2)
LH=F(125**2,4)/(H2*SCALE*SCALE)
G2=F(65,100); GY=F(36,100); GN=F(1,10); KM=F(1,100)
PREC=65
TINY=F(1,10**25)


def frac(x):
    if isinstance(x,F): return x
    if isinstance(x,sp.Rational): return F(int(x.p),int(x.q))
    return F(x)


def up(x,digits=45):
    x=frac(x); q=10**digits
    return F(-((-x.numerator*q)//x.denominator),q)


def down(x,digits=45):
    x=frac(x);q=10**digits
    return F((x.numerator*q)//x.denominator,q)


def sqrt_pair(x,digits=65):
    x=frac(x);assert x>=0
    q=10**digits;k=math.isqrt(x.numerator*q*q//x.denominator)
    if F(k*k,q*q)==x:return F(k,q),F(k,q)
    return F(k,q),F(k+1,q)


def sqrup(x):return sqrt_pair(x,80)[1]


@dataclass(frozen=True)
class I:
    lo:F
    hi:F
    def __init__(self,a,b=None):
        object.__setattr__(self,'lo',frac(a));object.__setattr__(self,'hi',frac(a if b is None else b))
        assert self.lo<=self.hi
    def __add__(self,o):
        o=asI(o);return I(self.lo+o.lo,self.hi+o.hi)
    __radd__=__add__
    def __neg__(self):return I(-self.hi,-self.lo)
    def __sub__(self,o):return self+-asI(o)
    def __rsub__(self,o):return asI(o)+-self
    def __mul__(self,o):
        o=asI(o);v=[a*b for a in (self.lo,self.hi) for b in(o.lo,o.hi)];return I(min(v),max(v))
    __rmul__=__mul__
    def __truediv__(self,o):
        o=asI(o);assert not o.lo<=0<=o.hi;return self*I(1/o.hi,1/o.lo)
    def __rtruediv__(self,o):return asI(o)/self
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        ans=I(1)
        for _ in range(n):ans=ans*self
        return ans
    def abs(self):return max(abs(self.lo),abs(self.hi))
    def mid(self):return (self.lo+self.hi)/2
    def rounded(self,digits=PREC):return I(down(self.lo,digits),up(self.hi,digits))


def asI(x):return x if isinstance(x,I) else I(x)


def log_pair(x):
    x=frac(x);assert x>0
    k=x.numerator.bit_length()-x.denominator.bit_length()
    y=x/F(2)**k
    if y<1:k-=1;y*=2
    if y>=2:k+=1;y/=2
    assert 1<=y<2
    def core(z):
        a=(z-1)/(z+1)
        v=sum((a**(2*j+1)/F(2*j+1) for j in range(90)),F(0))*2
        tail=2*a**181/(F(181)*(1-a*a))
        return I(v,v+tail)
    ans=core(y)+k*core(F(2))
    return ans.rounded()


def eval_expr(x):
    x=sp.sympify(x)
    if x.is_Rational:return I(frac(x))
    if x.is_Add:return sum((eval_expr(a) for a in x.args),I(0)).rounded()
    if x.is_Mul:
        out=I(1)
        for a in x.args:out=(out*eval_expr(a)).rounded()
        return out
    if x.is_Pow:
        base,power=x.args;b=eval_expr(base)
        if power.is_Integer:
            if int(power)>=0:return (b**int(power)).rounded()
            return (1/(b**int(-power))).rounded()
        if power==sp.Rational(1,2):
            assert b.lo>=0
            return I(sqrt_pair(b.lo)[0],sqrt_pair(b.hi)[1])
        if power==sp.Rational(-1,2):return 1/eval_expr(sp.sqrt(base))
    raise ValueError(f'Unsupported exact expression {x}')


def izeros(n,m=None):return [[I(0) for _ in range(n if m is None else m)] for _ in range(n)]
def zmat(n,m=None):return [[F(0) for _ in range(n if m is None else m)] for _ in range(n)]
def eye(n):return [[F(int(i==j)) for j in range(n)] for i in range(n)]
def tr(A):return sum(A[i][i] for i in range(len(A)))
def transpose(A):return list(map(list,zip(*A)))
def mm(A,B):return [[sum((a*b for a,b in zip(row,col)),F(0)) for col in zip(*B)] for row in A]
def add(A,B):return [[a+b for a,b in zip(r,s)] for r,s in zip(A,B)]
def sm(c,A):return [[c*x for x in r] for r in A]
def fro(A):return sqrup(sum((x*x for row in A for x in row),F(0)))
def froI(A):return sqrup(sum((x.abs()**2 for row in A for x in row),F(0)))
def midmat(A):return [[x.mid() for x in row] for row in A]
def errmat(A):return sqrup(sum((((x.hi-x.lo)/2)**2 for row in A for x in row),F(0)))
def norm1(A):return max(sum(abs(A[i][j]) for i in range(len(A))) for j in range(len(A)))
def dotI(A,B):return sum((a*b for r,s in zip(A,B) for a,b in zip(r,s)),I(0))


def positive(A):
    """Exact rational LDL with no pivoting; true precisely for SPD matrices."""
    n=len(A);L=eye(n);d=[]
    for i in range(n):
        di=A[i][i]-sum(L[i][k]**2*d[k] for k in range(i))
        if di<=0:return False
        d.append(di)
        for j in range(i+1,n):L[j][i]=(A[j][i]-sum(L[j][k]*L[i][k]*d[k] for k in range(i)))/di
    return True


def spmat(A):return sp.Matrix([[sp.Rational(x) for x in row] for row in A])
def mpval(x):return mp.mpf(x.numerator)/x.denominator

def mp_matrix(A):return mp.matrix([[mpval(x) for x in row] for row in A])


def matrix_coefficients(expr,t):
    """Each coefficient is evaluated with exact rational interval arithmetic."""
    sub=dict(zip(t,TARGET))
    def at(A):return [[eval_expr(sp.simplify(A[i,j].subs(sub))) for j in range(A.cols)] for i in range(A.rows)]
    assert all(sp.simplify(v)==0 for v in expr-expr.T)
    a0=at(expr)
    ai=[at(expr.diff(x)) for x in t]
    aij=[[at(expr.diff(x).diff(y)) for y in t] for x in t]
    assert all(v==0 for x in t for y in t for z in t for v in expr.diff(x).diff(y).diff(z))
    return a0,ai,aij


def build_sectors():
    t=sp.symbols('h x c a b p q',real=True)
    h,x,c,a,b,p,q=t
    rat=lambda v:sp.Rational(v)
    u=sp.sqrt(rat(U2));f=rat(f0);w=rat(w0)
    Q=sp.symbols('Xr Xi cr ci ar ai br bi',real=True)
    X,chi,e1,e2=[(Q[k]+sp.I*Q[k+1])/sp.sqrt(2) for k in (0,2,4,6)]
    ab=lambda z:sp.expand(z*sp.conjugate(z))
    V=rat(LAM)*((ab(X)-f*f)**2+(ab(chi)-w*w)**2+(ab(e1)-u*u)**2+(ab(e2)-u*u)**2+ab(e1*e1-u*u/w*chi)+ab(e2*e2+u*u/w*chi))
    phi=sp.Matrix([sp.sqrt(2)*f*x,0,sp.sqrt(2)*w*c,0,sp.sqrt(2)*u*a,sp.sqrt(2)*u*b,sp.sqrt(2)*u*p,sp.sqrt(2)*u*q])
    tree=sp.hessian(V,Q).subs(dict(zip(Q,phi)))
    qs=[sp.Matrix([1,0]),sp.Matrix([4,2]),sp.Matrix([2,1]),sp.Matrix([2,1])]
    metric=rat(GN*GN)*sp.Matrix([[1,rat(KM)],[rat(KM),1]]).inv()
    gg=sp.zeros(8)
    for i in range(4):
        for j in range(4):
            kij=(qs[i].T*metric*qs[j])[0]
            vi=sp.Matrix([-phi[2*i+1],phi[2*i]])
            vj=sp.Matrix([-phi[2*j+1],phi[2*j]])
            gg[2*i:2*i+2,2*j:2*j+2]=kij*vi*vj.T
    scalar=sp.simplify(tree+gg)
    weights=[rat(f0*f0)*x*x,c*c,rat(U2)*(a*a+b*b),rat(U2)*(p*p+q*q)]
    vector=sp.zeros(2)
    for wt,qq in zip(weights,qs):
        ap,am=qq[0]+qq[1],qq[0]-qq[1]
        vector[0,0]+=rat(GN*GN/(1+KM))*wt*ap*ap
        vector[1,1]+=rat(GN*GN/(1-KM))*wt*am*am
        vector[0,1]+=rat(GN*GN)*wt*ap*am/sp.sqrt(rat(1-KM*KM))
    vector[1,0]=vector[0,1]
    yd=[F('7.462090719559042e-5'),F('3.490076133471961e-4')]
    m1,m2=[rat(y)*sp.sqrt(rat(H2*(1+f0*f0))) for y in yd]
    md=sp.Matrix([[m1*h,0,0,0,0],[0,m2*h,0,0,0],[0,0,sp.sqrt(rat(MD2))*x,-u*(a+sp.I*b),u*(q-sp.I*p)],[f*x,0,0,1,0],[0,f*x,0,0,1]])
    aa=sp.simplify(md*md.H)
    rr=aa.applyfunc(sp.re);ii=aa.applyfunc(sp.im)
    downreal=rr.row_join(-ii).col_join(ii.row_join(rr))
    sectors=[('singlet_scalars',scalar,1,F(3,2)),('new_vectors_transverse',vector,3,F(5,6)),('new_longitudinal_ghost',vector,-1,F(3,2)),('down_active',downreal,-6,F(3,2)),('exotic_E',sp.Matrix([[rat(f0*f0)*x*x]]),-12,F(3,2))]
    vs2=2*rat(H2)
    mw=rat(G2*G2/4)*vs2*h*h
    mz=rat((G2*G2+GY*GY)/4)*vs2*h*h
    gold=rat(LH)*vs2*(h*h-1)
    radial=rat(LH)*vs2*(3*h*h-1)
    for name,ex,weight,cc in [('H_radial',radial,1,F(3,2)),('H_charged',gold+mw,2,F(3,2)),('H_neutral_goldstone',gold+mz,1,F(3,2)),('W_transverse',mw,6,F(5,6)),('Z_transverse',mz,3,F(5,6)),('W_longitudinal_ghost',mw,-2,F(3,2)),('Z_longitudinal_ghost',mz,-1,F(3,2))]:sectors.append((name,sp.Matrix([[ex]]),weight,cc))
    O=sp.Matrix([[sp.Rational(v) for v in row] for row in [
        ['.9949214278820424','-.10065309676120304','.0005535824578989174'],
        ['.10058286340456901','.9939894882430653','-.04322019032381793'],
        ['.0037999908546732693','.04305637437905258','.9990654176253102']]])
    Yu=O*sp.diag(*map(sp.Rational,['.00000584','.00295','.8242']))*O.T
    sectors.append(('up_literal_Yu',rat(H2)*h*h*Yu*Yu.T,-12,F(3,2)))
    for name,ys,mult in [('leptons',[F('2.94e-6'),F('6.07e-4'),F('.0102')],-4),('bottom',[F('.01321')],-12)]:
        for i,y in enumerate(ys):sectors.append((f'{name}_{i}',sp.Matrix([[rat(y*y*H2)*h*h]]),mult,F(3,2)))
    return [(name,matrix_coefficients(A,t),F(weight),cc) for name,A,weight,cc in sectors]


def center_spectral(coeff,const):
    A0,Ai,Aij=coeff;n=len(A0)
    a0=midmat(A0);ai=list(map(midmat,Ai));aij=[[midmat(x) for x in row] for row in Aij]
    ev,Ump=mp.eigsy(mp_matrix(a0))
    # Exact repeated eigenvalues use one common rational proposal. The active
    # down realification has two copies of each eigenvalue at the center.
    vals=[F(mp.nstr(v,72)) for v in ev]
    for k in range(1,n):
        if abs(vals[k]-vals[k-1])<F(1,10**65):vals[k]=vals[k-1]
    U=[[F(mp.nstr(Ump[i,j],72)) for j in range(n)] for i in range(n)]
    ut=transpose(U)
    ort=add(mm(ut,U),sm(-1,eye(n)))
    eps=fro(ort);assert eps<TINY
    Lam=zmat(n)
    for i,v in enumerate(vals):Lam[i][i]=v
    residual=fro(add(a0,sm(-1,mm(mm(U,Lam),ut))))
    tau=3*eps
    delta=residual+errmat(A0)+tau*fro(Lam)
    assert delta<TINY,(float(delta),float(residual),float(errmat(A0)),float(eps))
    lower=min(vals)-delta
    assert lower>0
    upper=max(vals)+delta
    logs=[log_pair(x) for x in vals]
    prime=[2*I(x)*(logs[i]-const+F(1,2)) for i,x in enumerate(vals)]
    DD=[[2*logs[i]-2*const+3 if vals[i]==vals[j] else (prime[i]-prime[j])/(vals[i]-vals[j]) for j in range(n)] for i in range(n)]
    # The complete convex interval between A and its exactly orthogonalized
    # spectral proposal remains positive; all these tests are rational.
    ll=log_pair(lower);lu=log_pair(upper)
    lips=2*max(abs(ll.lo),abs(lu.hi))+abs(3-2*const)
    pf=sqrup(sum(x.abs()**2 for x in prime))
    et=[mm(mm(ut,B),U) for B in ai]
    et2=[[mm(mm(ut,B),U) for B in row] for row in aij]
    norms=[froI(B) for B in Ai]
    errs=[errmat(B)+tau*fro(midmat(B)) for B in Ai]
    def linear(B,Brot):
        approx=sum((prime[k]*Brot[k][k] for k in range(n)),I(0))
        en=errmat(B)+tau*fro(midmat(B))
        error=lips*delta*froI(B)+pf*en
        return (approx+I(-error,error)).rounded()
    grad=[linear(Ai[i],et[i]) for i in range(N)]
    hess=izeros(N)
    for i in range(N):
        for j in range(N):
            v=linear(Aij[i][j],et2[i][j])
            v+=sum((DD[a][b]*et[i][a][b]*et[j][b][a] for a in range(n) for b in range(n)),I(0))
            error=2*delta/lower*norms[i]*norms[j]+lips*(errs[i]*norms[j]+errs[j]*(norms[i]+errs[i]))
            hess[i][j]=(v+I(-error,error)).rounded()
    return grad,hess,dict(orthogonality_error=eps,spectral_residual=residual,spectral_distance=delta,mass_lower=lower,mass_upper=upper)


def relative_bound(A0,E):
    if froI(E)==0:return F(0)
    mid=midmat(A0);emid=midmat(E)
    # Numerical generalized eigenvalues propose a rational radius. Rational
    # LDL of both signs is the acceptance gate.
    av,au=mp.eigsy(mp_matrix(mid))
    root=au*mp.diag([1/mp.sqrt(x) for x in av])*au.T
    vals=mp.eigsy(root*mp_matrix(emid)*root,eigvals_only=True)
    proposal=F(mp.nstr(max(abs(v) for v in vals),25))
    r=max(F(1,10**20),up(proposal*F(101,100),18))
    for _ in range(6):
        err=r*errmat(A0)+errmat(E)
        minus=add(sm(r,mid),sm(-1,emid));plus=add(sm(r,mid),emid)
        for i in range(len(mid)):minus[i][i]-=err;plus[i][i]-=err
        if positive(minus) and positive(plus):return r
        r*=2
    raise AssertionError('relative LDL could not certify')


def third_bounds(coeff,const,radii,metadata):
    A0,Ai,Aij=coeff
    ri=[relative_bound(A0,E) for E in Ai]
    rij=[[relative_bound(A0,E) for E in row] for row in Aij]
    rho=sum(ri[i]*radii[i] for i in range(N))+sum(rij[i][j]*radii[i]*radii[j] for i in range(N) for j in range(N))/2
    assert rho<F(1,2),(float(rho),ri)
    rel=[(ri[i]+sum(rij[i][j]*radii[j] for j in range(N)))/(1-rho) for i in range(N)]
    n2=[[froI(E) for E in row] for row in Aij]
    n1=[froI(Ai[i])+sum(n2[i][j]*radii[j] for j in range(N)) for i in range(N)]
    low=(1-rho)*metadata['mass_lower'];high=(1+rho)*metadata['mass_upper']
    lip=2*max(abs(log_pair(low).lo),abs(log_pair(high).hi))+abs(3-2*const)
    third=[[[F(0) for _ in range(N)] for _ in range(N)] for _ in range(N)]
    for i in range(N):
        for j in range(N):
            for k in range(N):
                frechet=2*min(rel[k]*n1[i]*n1[j],rel[j]*n1[i]*n1[k],rel[i]*n1[j]*n1[k])
                chain=lip*(n2[i][j]*n1[k]+n2[i][k]*n1[j]+n2[j][k]*n1[i])
                third[i][j][k]=up(frechet+chain)
    return third,dict(relative_radius=rho,relative_first_derivatives=ri,relative_second_derivatives=rij,mass_lower=low,mass_upper=high)


def load_quality():
    path=ROOT/'round_007/strong_cp_vacuum_quality/verify_potential_quality.py'
    spec=importlib.util.spec_from_file_location('quality007',path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m,path


def jsonable(x):
    if isinstance(x,F):return float(x)
    if isinstance(x,I):return dict(lower=float(x.lo),upper=float(x.hi))
    if isinstance(x,dict):return {k:jsonable(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [jsonable(v) for v in x]
    return x


def main():
    # An anisotropic box retains the largest quality-driven Higgs movement
    # while making no unnecessary large-singlet excursion.
    radii=[F(1,100000)]+[F(1,10000000)]*6
    sectors=build_sectors()
    # pi enclosure by Machin's alternating arctan series, exact rational.
    def atan(x,terms):
        s=sum(((-1)**k*x**(2*k+1)/F(2*k+1) for k in range(terms)),F(0))
        nxt=(-1)**terms*x**(2*terms+1)/F(2*terms+1)
        return I(min(s,s+nxt),max(s,s+nxt))
    pi=(16*atan(F(1,5),110)-4*atan(F(1,239),35)).rounded()
    norm=1/(64*pi*pi)
    g=[I(0) for _ in range(N)];H=izeros(N);T=[[[F(0) for _ in range(N)] for _ in range(N)] for _ in range(N)]
    records=[]
    for name,coeff,weight,const in sectors:
        gn,hn,meta=center_spectral(coeff,const)
        tn,box=third_bounds(coeff,const,radii,meta)
        for i in range(N):
            g[i]=(g[i]+weight*norm*gn[i]).rounded()
            for j in range(N):
                H[i][j]=(H[i][j]+weight*norm*hn[i][j]).rounded()
                for k in range(N):T[i][j][k]+=up(abs(weight)*norm.hi*tn[i][j][k])
        records.append(dict(name=name,weight=weight,const=const,center=meta,box=box))
        print(name,'certified',flush=True)
    # Finite counterterms are defined by the exact unperturbed loop potential.
    # These are their enclosures, not approximate numbers fed back into a loop.
    raw_gradient=list(g)
    raw_hessian=[list(row) for row in H]
    dcH=H[0][0]-g[0]
    dlambda=-dcH/(8*H2*H2)
    for j,rad in [(0,0),(1,1),(2,2),(3,3),(4,3),(5,6),(6,6)]:H[j][j]-=g[rad]/TARGET[rad]
    H[0][0]=I(0)
    T[0][0][0]+=up(3*dcH.abs()*(1+radii[0]))
    # Combine the new loop enclosure with old exact polynomial quality tools.
    quality,helper_path=load_quality()
    tree,P,polys,params=quality.build_polynomials(F(1,10))
    # All polynomial tools are in physical GeV^4; loop quantities use MF^4.
    P=[[v*SCALE**4 for v in row] for row in P]
    # Use largest singlet preconditioner over delta in [.1,1]; its tree
    # variation remains delta-invariant and finite quality source decreases.
    Pmax=[[v*(100 if i else 1) for v in row] for i,row in enumerate(P)]
    _,pt=quality.precondition(tree,[[v/SCALE**4 for v in row] for row in P])
    A_tree=zmat(N)
    for i in range(N):
        for j in range(N):
            pt[i][j][quality.ZERO]=pt[i][j].get(quality.ZERO,F(0))-int(i==j)
            # anisotropic monomial radius
            A_tree[i][j]=sum(abs(c)*math.prod(radii[k]**p[k] for k in range(N)) for p,c in pt[i][j].items())
    b=[F(0)]*N;Aq=zmat(N)
    for op,poly in polys:
        if op['degree']<5:continue
        pg,ph=quality.precondition(poly,[[v/SCALE**4 for v in row] for row in P])
        for i in range(N):
            b[i]+=abs(pg[i].get(quality.ZERO,F(0)))
            for j in range(N):Aq[i][j]+=sum(abs(c)*math.prod(radii[k]**p[k] for k in range(N)) for p,c in ph[i][j].items())
    # The previous uniform all-degree tail was built on a larger radius.
    # Reuse only its rational construction, not floating output values.
    _,uu=quality.sqrt_interval(params['u2']);_,hh=quality.sqrt_interval(quality.H2)
    S=(2*params['f']+2*params['w']+4*uu+hh)/quality.LAMBDA
    B=1+2*quality.RADIUS;n=7;ss=S*B
    tg=quality.LAMBDA**4*S**n*(F(n)/(1-S)+S/(1-S)**2)
    th=quality.LAMBDA**4*S**n*B**(n-2)*(F(n*(n-1))/(1-ss)+2*n*ss/(1-ss)**2+2*ss*ss/(1-ss)**3)
    for i in range(N):
        ps=sum(abs(x) for x in Pmax[i])/SCALE**4
        b[i]+=ps*tg
        for j in range(N):Aq[i][j]+=ps*th
    # Center loops and finite-radius variation, with exact coefficient boxes.
    PH=[[sum((Pmax[i][k]*H[k][j] for k in range(N)),I(0)) for j in range(N)] for i in range(N)]
    loop_center=[[x.abs() for x in row] for row in PH]
    loop_variation=[[sum(abs(Pmax[i][a])*T[a][j][k]*radii[k] for a in range(N) for k in range(N)) for j in range(N)] for i in range(N)]
    A=[[up(A_tree[i][j]+Aq[i][j]+loop_center[i][j]+loop_variation[i][j]) for j in range(N)] for i in range(N)]
    rows=[sum(A[i][j]*radii[j] for j in range(N))/radii[i] for i in range(N)]
    mapping=[b[i]/radii[i]+rows[i] for i in range(N)]
    print('weighted contraction',list(map(float,rows)),flush=True)
    print('self mapping',list(map(float,mapping)),flush=True)
    assert max(rows)<1 and max(mapping)<1
    env=list(radii)
    for _ in range(150):env=[up(b[i]+sum(A[i][j]*env[j] for j in range(N)),35) for i in range(N)]
    assert all(b[i]+sum(A[i][j]*env[j] for j in range(N))<=env[i] for i in range(N))
    quality_result=quality_over_envelope(env,quality)
    old_display=quality.quality_over_envelope(env)
    assert quality_result['total_tree_quality_bound_over_vacuum_basin']==old_display['total_tree_quality_bound_over_vacuum_basin']
    rational=lambda v: str(v.numerator)+'/'+str(v.denominator)
    certificate_fractions={
        'contraction_upper':rational(up(max(rows),35)),
        'self_mapping_upper':rational(up(max(mapping),35)),
        'radii':[rational(v) for v in radii],
        'coordinate_envelope':[rational(v) for v in env],
        'source_upper':[rational(up(v,35)) for v in b],
        'all_acceptance_comparisons_exact_rational':True,
    }
    result=dict(status='Rationally certified finite-radius local basin for the specified renormalizable one-loop potential plus classical all-degree quality',
        truncation='V0 + V1[V0 quadratic fluctuation operators] + finite one-loop counterterms + DeltaV_quality; quality insertions inside V1 excluded',
        delta_interval=[.1,1.],gauge='background R_xi xi=1',mixing_boundary='K_YA=K_YT=0, K_AT=.01 at mu=MF',radii=radii,
        weighted_contraction_rows=rows,weighted_self_mapping_rows=mapping,
        source=b,envelope=env,center_loop_matrix=loop_center,loop_variation_matrix=loop_variation,
        finite_Higgs_quartic=dlambda,sectors=records,tree_quality=quality_result,
        exact_rational_certificate=certificate_fractions,
        up_input='Literal rational O diag(yu) O^T from round007; no exact orthogonality assumption on printed O',
        raw_loop_gradient=raw_gradient,raw_loop_hessian=raw_hessian,
        helper_sha256=hashlib.sha256(helper_path.read_bytes()).hexdigest(),
        not_claimed=['Quality insertions inside loops','Two-loop full potential','Total physical theta','Pole masses','Global minimum','RG stability or experimental fit'])
    (HERE/'quantum_basin_results.json').write_text(json.dumps(jsonable(result),indent=2)+'\n')
    print(json.dumps(jsonable(dict(envelope=env,contraction=max(rows),mapping=max(mapping),quality=quality_result['total_tree_quality_bound_over_vacuum_basin'])),indent=2))

if __name__=='__main__':main()
