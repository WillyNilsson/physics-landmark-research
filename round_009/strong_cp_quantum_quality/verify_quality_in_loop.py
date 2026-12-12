#!/usr/bin/env python3
"""All-degree scalar-potential quality inside the one-loop fluctuation operator.

This extends the round008 finite-radius theorem. Colored mass-quality insertions,
derivative operators, and total-theta matching are separate obligations.
"""
from __future__ import annotations
from fractions import Fraction as F
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import sys
import sympy as sp

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
OLD=ROOT/'round_008/strong_cp_quantum_vacuum'
sys.path.insert(0,str(OLD))
import verify_quantum_basin as prior
from quantum_quality_envelope import quality_over_envelope
quality,quality_path=prior.load_quality()
sys.set_int_max_str_digits(0)
R=[F(3,100000)]+[F(1,10000000)]*6
TARGET12=(0,0,1,0,1,0,1,0,1,0,0,-1)
ACTIVE=[2,4,6,8,9,10,11]
PASSIVE=[i for i in range(12) if i not in ACTIVE]
DELTA=F(1,10)
SCALE=F(100000)
N=7


def zero(n=12):return [[F(0) for _ in range(n)] for _ in range(n)]

def matadd(A,B):return [[a+b for a,b in zip(row,col)] for row,col in zip(A,B)]

def scaled(A,c):return [[c*x for x in row] for row in A]

def norm(A,ids=None):
    if ids is None:ids=range(len(A))
    return prior.sqrup(sum((A[i][j]**2 for i in ids for j in ids),F(0)))

def normcross(A):return prior.sqrup(sum((A[i][j]**2 for i in range(4) for j in range(4,12)),F(0)))

def tail_derivative(k,S,B,n=7):
    falling=lambda a,j:math.prod(range(a-j+1,a+1))
    q=S*B
    terms=sum((F(math.comb(k,j)*falling(n,k-j)*math.factorial(j))*q**j/(1-q)**(j+1) for j in range(k+1)),F(0))
    return (quality.LAMBDA/SCALE)**4*S**n*B**(n-k)*terms


def full_quality_hessians(return_operators=False):
    """Complete canonical12x12 Hessian and first two chart derivatives.

    Differentiate in all12 canonical directions before restricting the five
    gauge-chart coordinates. The remaining polynomials have seven variables.
    """
    z=sp.symbols('z0:12',real=True)
    t=[z[i]+TARGET12[i] for i in range(12)]
    fields=[]
    for i in [4,6,8,10]:
        a=t[i]+sp.I*t[i+1];fields.extend([a,sp.conjugate(a)])
    hh=sum(t[i]**2 for i in range(4))
    f=quality.F0/DELTA;w=quality.MF/DELTA;u2=quality.U2/DELTA**2
    physical_square=[2*quality.H2]*4+[2*f*f]*2+[2*w*w]*2+[2*u2]*4
    dlo=[quality.sqrt_interval(x)[0]/SCALE for x in physical_square]
    invscale=[[1/(dlo[i]*dlo[j]) for j in range(12)] for i in range(12)]
    E=zero();Ei=[zero() for _ in range(N)];Eij=[[zero() for _ in range(N)] for _ in range(N)]
    counts={5:0,6:0};maxterms=0;operators=[]
    for op in quality.catalog():
        if op['degree']<5:continue
        pp=op['powers'];nx=sum(pp[:2]);nw=sum(pp[2:4]);ne=sum(pp[4:])
        assert ne%2==0
        amplitude=f**nx*w**nw*u2**(ne//2)*quality.H2**op['hpower']*quality.LAMBDA**(4-op['degree'])/SCALE**4
        raw=hh**op['hpower']
        for field,power in zip(fields,pp):raw*=field**power
        real=raw if op['self_conjugate'] else raw+sp.conjugate(raw)
        poly={powers:quality.rational(coef)*amplitude for powers,coef in sp.Poly(sp.expand(real),*z).terms() if coef}
        maxterms=max(maxterms,len(poly));counts[op['degree']]+=1
        hess=[[{} for _ in range(12)] for _ in range(12)]
        for powers,coef in poly.items():
            available=[a for a in range(12) if powers[a]]
            for a in available:
                for b in available:
                    mult=powers[a]*(powers[b]-int(a==b))
                    if not mult:continue
                    rem=list(powers);rem[a]-=1;rem[b]-=1
                    if any(rem[j] for j in PASSIVE):continue
                    key=tuple(rem[j] for j in ACTIVE)
                    hess[a][b][key]=hess[a][b].get(key,F(0))+coef*mult
        for a in range(12):
            for b in range(12):
                scale=invscale[a][b]
                for powers,coef in hess[a][b].items():
                    if not coef:continue
                    base=abs(coef)*scale
                    E[a][b]+=base*math.prod(R[k]**powers[k] for k in range(N))
                    for i in range(N):
                        if not powers[i]:continue
                        v=base*powers[i]*math.prod(R[k]**(powers[k]-int(k==i)) for k in range(N))
                        Ei[i][a][b]+=v
                        for j in range(N):
                            pj=powers[j]-int(j==i)
                            if pj:Eij[i][j][a][b]+=v*pj/R[j]
        if return_operators:
            operators.append(dict(operator=op,amplitude=amplitude,hessian_polynomials=hess))
    assert counts=={5:17,6:61}
    # Ordered words include both complex components of the Higgs doublet;
    # this covers internal charged-Higgs fluctuations, not only the chart.
    _,u=quality.sqrt_interval(u2);_,h=quality.sqrt_interval(quality.H2)
    S=(2*f+2*w+4*u+4*h)/quality.LAMBDA
    B=1+2*max(R)
    assert S*B<1
    tails={k:tail_derivative(k,S,B) for k in (2,3,4)}
    # For the uniform tail combine largest fields at delta=.1 and largest
    # inverse canonical singlet scale at delta=1.
    tail_dlo=[dlo[i]*(DELTA if i>=4 else 1) for i in range(12)]
    for a in range(12):
        for b in range(12):
            scale=1/(tail_dlo[a]*tail_dlo[b])
            E[a][b]+=tails[2]*scale
            for i in range(N):
                Ei[i][a][b]+=tails[3]*scale
                for j in range(N):Eij[i][j][a][b]+=tails[4]*scale
    # Outward rounding bounds denominator growth without floating acceptance.
    E=[[prior.up(x) for x in row] for row in E]
    Ei=[[[prior.up(x) for x in row] for row in A] for A in Ei]
    Eij=[[[[prior.up(x) for x in row] for row in A] for A in row] for row in Eij]
    result=(E,Ei,Eij,dict(counts=counts,max_full_polynomial_terms=maxterms,ordered_word_ratio=S,tail_derivative_bounds=tails))
    return result+(operators,) if return_operators else result


def block_coefficients(sectors):
    """Block form of the baseline full12scalar matrix on the neutral chart."""
    selected={name:coeff for name,coeff,_,_ in sectors if name in ['singlet_scalars','H_radial','H_charged','H_neutral_goldstone']}
    coeff=selected['singlet_scalars']
    def expand(M):
        ans=prior.izeros(12)
        for i in range(8):
            for j in range(8):ans[i+4][j+4]=M[i][j]
        return ans
    A=expand(coeff[0]);Ai=[expand(x) for x in coeff[1]];Aij=[[expand(x) for x in row] for row in coeff[2]]
    for k,name in enumerate(['H_charged','H_charged','H_radial','H_neutral_goldstone']):
        q=selected[name];A[k][k]=q[0][0][0]
        for i in range(N):
            Ai[i][k][k]=q[1][i][0][0]
            for j in range(N):Aij[i][j][k][k]=q[2][i][j][0][0]
    return A,Ai,Aij


def baseline_scalar_bounds(sectors):
    coeff=block_coefficients(sectors)
    details=[]
    for name,q,_,const in sectors:
        if name not in ['singlet_scalars','H_radial','H_charged','H_neutral_goldstone']:continue
        _,_,meta=prior.center_spectral(q,const)
        _,box=prior.third_bounds(q,const,R,meta)
        details.append(dict(name=name,**box))
    low=min(x['mass_lower'] for x in details)
    high=max(x['mass_upper'] for x in details)
    snext=[x for x in details if x['name']=='singlet_scalars'][0]
    shigh=snext['mass_upper']
    hhigh=max(x['mass_upper'] for x in details if x['name']!='singlet_scalars')
    def prime_bound(m,M):
        vals=[(2*prior.I(x)*(prior.log_pair(x)-1)).abs() for x in (m,M)]
        if m<=1<=M:vals.append(F(2))
        return max(vals)
    fpH=2*prime_bound(low,hhigh)
    fpS=prior.sqrup(F(8))*prime_bound(snext['mass_lower'],shigh)
    A,Ai,Aij=coeff
    n2=[[prior.froI(x) for x in row] for row in Aij]
    n1=[prior.froI(Ai[i])+sum(n2[i][j]*R[j] for j in range(N)) for i in range(N)]
    return low,high,fpH,fpS,n1,n2,details


def loop_difference_bounds(E,Ei,Eij,base):
    low,high,fpH,fpS,a1,a2,details=base
    e0=norm(E);e1=list(map(norm,Ei));e2=[[norm(x) for x in row] for row in Eij]
    assert e0<low/2,(float(e0),float(low))
    m,M=low-e0,high+e0
    L=2*max(abs(prior.log_pair(m).lo),abs(prior.log_pair(M).hi))
    relative=e0/m
    # A conservative exact upper bound on the scalar loop factor. Pi>3.14.
    loop=F(1,64)/F(314,100)**2
    g=[];h=zero(N)
    for i in range(N):
        g.append(prior.up(loop*(L*e0*(a1[i]+e1[i])+fpH*norm(Ei[i],range(4))+fpS*norm(Ei[i],range(4,12)))))
        for j in range(N):
            value=L*e0*(a2[i][j]+e2[i][j])+fpH*norm(Eij[i][j],range(4))+fpS*norm(Eij[i][j],range(4,12))
            value+=2*relative*a1[i]*a1[j]+L*(e1[i]*a1[j]+e1[j]*a1[i]+e1[i]*e1[j])
            h[i][j]=prior.up(loop*value)
    return g,h,dict(scalar_quality_Hessian_Frobenius=e0,scalar_quality_first_Frobenius=e1,
        scalar_quality_second_Frobenius=e2,baseline_positive_lower=low,augmented_positive_lower=m,
        relative_perturbation=relative,trace_Hessian_Lipschitz=L,baseline_scalar_details=details,
        gradient_envelope=g,Hessian_envelope=h)


def recertify_baseline(sectors):
    """The published round008 algorithm re-evaluated on the wider Higgs box.

    This is deliberately a transparent local continuation: no old result is
    extended outside its proven chart, and no old source/output is mutated.
    """
    def atan(x,terms):
        s=sum(((-1)**k*x**(2*k+1)/F(2*k+1) for k in range(terms)),F(0))
        nxt=(-1)**terms*x**(2*terms+1)/F(2*terms+1)
        return prior.I(min(s,s+nxt),max(s,s+nxt))
    pi=(16*atan(F(1,5),110)-4*atan(F(1,239),35)).rounded()
    assert pi.lo>F(314,100)
    loop=1/(64*pi*pi)
    g=[prior.I(0) for _ in range(N)];H=prior.izeros(N)
    T=[[[F(0) for _ in range(N)] for _ in range(N)] for _ in range(N)]
    records=[]
    for name,coeff,weight,const in sectors:
        gn,hn,meta=prior.center_spectral(coeff,const)
        tn,box=prior.third_bounds(coeff,const,R,meta)
        for i in range(N):
            g[i]=(g[i]+weight*loop*gn[i]).rounded()
            for j in range(N):
                H[i][j]=(H[i][j]+weight*loop*hn[i][j]).rounded()
                for k in range(N):T[i][j][k]+=prior.up(abs(weight)*loop.hi*tn[i][j][k])
        records.append(dict(name=name,center=meta,box=box))
        print(name,'baseline certified on enlarged box',flush=True)
    dcH=H[0][0]-g[0]
    for j,rad in [(0,0),(1,1),(2,2),(3,3),(4,3),(5,6),(6,6)]:H[j][j]-=g[rad]/prior.TARGET[rad]
    H[0][0]=prior.I(0)
    T[0][0][0]+=prior.up(3*dcH.abs()*(1+R[0]))
    tree,P,polys,params=quality.build_polynomials(F(1,10))
    _,pt=quality.precondition(tree,P)
    Pn=[[v*SCALE**4 for v in row] for row in P]
    Pmax=[[v*(100 if i else 1) for v in row] for i,row in enumerate(Pn)]
    At=zero(N)
    for i in range(N):
        for j in range(N):
            pt[i][j][quality.ZERO]=pt[i][j].get(quality.ZERO,F(0))-int(i==j)
            At[i][j]=sum(abs(c)*math.prod(R[k]**p[k] for k in range(N)) for p,c in pt[i][j].items())
    b=[F(0)]*N;Aq=zero(N)
    for op,poly in polys:
        if op['degree']<5:continue
        pg,ph=quality.precondition(poly,P)
        for i in range(N):
            b[i]+=abs(pg[i].get(quality.ZERO,F(0)))
            for j in range(N):Aq[i][j]+=sum(abs(c)*math.prod(R[k]**p[k] for k in range(N)) for p,c in ph[i][j].items())
    _,uu=quality.sqrt_interval(params['u2']);_,hh=quality.sqrt_interval(quality.H2)
    S=(2*params['f']+2*params['w']+4*uu+hh)/quality.LAMBDA
    B=1+2*max(R);n=7;ss=S*B
    tg=quality.LAMBDA**4*S**n*(F(n)/(1-S)+S/(1-S)**2)
    th=quality.LAMBDA**4*S**n*B**(n-2)*(F(n*(n-1))/(1-ss)+2*n*ss/(1-ss)**2+2*ss*ss/(1-ss)**3)
    for i in range(N):
        ps=sum(abs(x) for x in Pmax[i])/SCALE**4
        b[i]+=ps*tg
        for j in range(N):Aq[i][j]+=ps*th
    PH=[[sum((Pmax[i][k]*H[k][j] for k in range(N)),prior.I(0)) for j in range(N)] for i in range(N)]
    center=[[x.abs() for x in row] for row in PH]
    variation=[[sum(abs(Pmax[i][a])*T[a][j][k]*R[k] for a in range(N) for k in range(N)) for j in range(N)] for i in range(N)]
    A=[[prior.up(At[i][j]+Aq[i][j]+center[i][j]+variation[i][j]) for j in range(N)] for i in range(N)]
    return b,A,dict(weighted_contraction_rows=[sum(A[i][j]*R[j] for j in range(N))/R[i] for i in range(N)],sectors=records)


def main():
    E,Ei,Eij,meta=full_quality_hessians()
    print('full canonical quality Hessians and derivatives bounded',flush=True)
    sectors=prior.build_sectors()
    base=baseline_scalar_bounds(sectors)
    g,h,loopmeta=loop_difference_bounds(E,Ei,Eij,base)
    _,P,_,_=quality.build_polynomials(F(1))
    P=[[v*SCALE**4 for v in row] for row in P]
    bg=[sum(abs(P[i][a])*g[a] for a in range(N)) for i in range(N)]
    Ah=[[sum(abs(P[i][a])*h[a][j] for a in range(N)) for j in range(N)] for i in range(N)]
    extra_rows=[sum(Ah[i][j]*R[j] for j in range(N))/R[i] for i in range(N)]
    old_path=OLD/'quantum_basin_results.json'
    b,A,baseline=recertify_baseline(sectors)
    A=[[prior.up(A[i][j]+Ah[i][j]) for j in range(N)] for i in range(N)]
    b=[prior.up(b[i]+bg[i]) for i in range(N)]
    rows=[sum(A[i][j]*R[j] for j in range(N))/R[i] for i in range(N)]
    mapping=[b[i]/R[i]+rows[i] for i in range(N)]
    print('added source',list(map(float,bg)),flush=True)
    print('added rows',list(map(float,extra_rows)),flush=True)
    print('mapping',list(map(float,mapping)),flush=True)
    assert max(mapping)<1
    q=max(rows)
    envelope=list(R)
    for _ in range(150):
        envelope=[prior.up(b[i]+sum(A[i][j]*envelope[j] for j in range(N)),35) for i in range(N)]
    assert all(b[i]+sum(A[i][j]*envelope[j] for j in range(N))<=envelope[i] for i in range(N))
    result=quality_over_envelope(envelope,quality)
    out=dict(status='All-degree scalar-potential quality included inside the one-loop determinant with uniform local basin',
        delta_interval=[.1,1.],radii=R,added_preconditioned_source=bg,added_weighted_Hessian_rows=extra_rows,
        total_contraction=q,total_self_mapping=max(mapping),envelope=envelope,quality_derivatives=meta,
        scalar_loop_difference=loopmeta,tree_quality=result,baseline=baseline,
        exact_rational_certificate=dict(contraction_upper=str(prior.up(q,35)),self_mapping_upper=str(prior.up(max(mapping),35)),
            weighted_contraction_rows=[str(prior.up(x,35)) for x in rows],
            weighted_self_mapping_rows=[str(prior.up(x,35)) for x in mapping],
            source_upper=[str(prior.up(x,35)) for x in b],
            coordinate_envelope=[str(x) for x in envelope],
            augmented_scalar_spectrum_lower=str(prior.down(loopmeta['augmented_positive_lower'],35)),
            all_acceptance_comparisons_exact_rational=True),
        frozen_round008_result_sha256=hashlib.sha256(old_path.read_bytes()).hexdigest(),
        source_sha256={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in
            [Path(__file__),HERE/'quantum_quality_envelope.py',OLD/'verify_quantum_basin.py',quality_path]},
        scope='Complete scalar-potential-quality one-loop determinant plus unchanged renormalizable other sectors and fixed quality-zero finite conditions; colored fermionic-quality insertions and derivative operators excluded')
    (HERE/'quality_in_loop_results.json').write_text(json.dumps(prior.jsonable(out),indent=2)+'\n')
    print(json.dumps(prior.jsonable(dict(contraction=q,mapping=max(mapping),envelope=envelope,quality=result['total_tree_quality_bound_over_vacuum_basin'])),indent=2))

if __name__=='__main__':main()
