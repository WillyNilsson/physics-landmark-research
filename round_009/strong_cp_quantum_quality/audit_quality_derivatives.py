#!/usr/bin/env python3
"""Independent symbolic differentiation audit for scalar quality in the loop.

Construct physical complex fields directly, differentiate with SymPy in all
twelve real directions, then restrict the chart. The certificate instead
differentiates sparse monomial dictionaries. This audit is an algebraic check,
not a finite grid used to establish a uniform bound.
"""
from fractions import Fraction as F
import hashlib
import json
import math
from pathlib import Path
import sympy as sp
import verify_quality_in_loop as cert

HERE=Path(__file__).resolve().parent


def main():
    E,Ei,Eij,meta,records=cert.full_quality_hessians(return_operators=True)
    q=cert.quality
    z=sp.symbols('z0:12',real=True)
    t=[z[i]+cert.TARGET12[i] for i in range(12)]
    f=q.F0/cert.DELTA;w=q.MF/cert.DELTA;u2=q.U2/cert.DELTA**2
    vevs=list(map(sp.Rational,[f,w]))+[sp.sqrt(sp.Rational(u2))]*2
    fields=[]
    for k,i in enumerate((4,6,8,10)):
        value=vevs[k]*(t[i]+sp.I*t[i+1])
        fields.extend([value,sp.conjugate(value)])
    higgs=sp.Rational(q.H2)*sum(t[i]**2 for i in range(4))
    passive=dict.fromkeys([z[i] for i in cert.PASSIVE],0)
    active=[z[i] for i in cert.ACTIVE]
    square=[2*q.H2]*4+[2*f*f]*2+[2*w*w]*2+[2*u2]*4
    ds=[q.sqrt_interval(x)[0]/cert.SCALE for x in square]
    e=cert.zero();ei=[cert.zero() for _ in range(7)]
    eij=[[cert.zero() for _ in range(7)] for _ in range(7)]
    compared=0;nonzero=0;third=0;fourth=0

    def poly(expr):
        return {p:q.rational(c) for p,c in sp.Poly(expr,*active).terms() if c}

    def bound(expr):
        return sum((abs(c)*math.prod(cert.R[i]**p[i] for i in range(7)) for p,c in poly(expr).items()),F(0))

    for item in records:
        op=item['operator']
        raw=higgs**op['hpower']
        for field,power in zip(fields,op['powers']):raw*=field**power
        if not op['self_conjugate']:raw+=sp.conjugate(raw)
        raw=sp.expand(raw*sp.Rational(q.LAMBDA**(4-op['degree'])/cert.SCALE**4))
        hessian=sp.hessian(raw,z)
        singlet_degree=sum(op['powers'])
        for a in range(12):
            for b in range(12):
                expr=sp.expand(hessian[a,b].subs(passive))
                assert poly(expr)==item['hessian_polynomials'][a][b]
                compared+=1
                if expr==0:continue
                nonzero+=1
                # The finite perturbation scales as delta**(r_s-n_s), so
                # evaluating at .1 is a uniform entrywise envelope.
                assert singlet_degree>=int(a>=4)+int(b>=4)
                scale=1/(ds[a]*ds[b])
                e[a][b]+=scale*bound(expr)
                for i in range(7):
                    di=sp.diff(expr,active[i]);third+=1
                    ei[i][a][b]+=scale*bound(di)
                    for j in range(7):
                        dij=sp.diff(di,active[j]);fourth+=1
                        eij[i][j][a][b]+=scale*bound(dij)

    # Independent exact identity for the all-degree ordered-word tail.
    s,b=sp.symbols('s b',positive=True)
    tail=(s*b)**7/(1-s*b)
    for k in (2,3,4):
        falling=lambda n,j:math.prod(range(n-j+1,n+1))
        formula=s**7*b**(7-k)*sum(sp.binomial(k,j)*falling(7,k-j)*sp.factorial(j)*(s*b)**j/(1-s*b)**(j+1) for j in range(k+1))
        assert sp.cancel(sp.diff(tail,b,k)-formula)==0
    dlo_tail=[ds[i]*(cert.DELTA if i>=4 else 1) for i in range(12)]
    for a in range(12):
        for b in range(12):
            scale=1/(dlo_tail[a]*dlo_tail[b])
            e[a][b]+=meta['tail_derivative_bounds'][2]*scale
            assert cert.prior.up(e[a][b])==E[a][b]
            for i in range(7):
                ei[i][a][b]+=meta['tail_derivative_bounds'][3]*scale
                assert cert.prior.up(ei[i][a][b])==Ei[i][a][b]
                for j in range(7):
                    eij[i][j][a][b]+=meta['tail_derivative_bounds'][4]*scale
                    assert cert.prior.up(eij[i][j][a][b])==Eij[i][j][a][b]
    result=dict(status='Every finite operator and derivative envelope agrees with independent physical-field symbolic differentiation',
        potential_operators=len(records),full_Hessian_polynomials_checked=compared,
        nonzero_full_Hessian_polynomials=nonzero,third_derivative_polynomials_checked=third,
        fourth_derivative_polynomials_checked=fourth,tail_closed_form_identities=[2,3,4],
        delta_scaling_nonnegative_for_every_finite_Hessian_entry=True,
        all_aggregate_envelopes_agree_exactly=True,
        verifier_sha256=hashlib.sha256((HERE/'verify_quality_in_loop.py').read_bytes()).hexdigest())
    (HERE/'quality_derivative_audit_results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
