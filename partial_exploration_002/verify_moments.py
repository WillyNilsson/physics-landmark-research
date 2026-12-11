#!/usr/bin/env python3
"""Exact coefficient, moment, distribution and compressed chain checks.
Real-axis values and on-site logarithms are high-precision diagnostics, not the proof.
"""
from collections import Counter
from fractions import Fraction
from math import comb
import mpmath as mp
import json
from pathlib import Path


def canonical(r):
    m=4*r
    a=[comb(5*r,k)*comb(5*r-k-1,2*r-k) for k in range(2*r+1)]
    c=[sum((-1)**(d-k)*comb(5*r,d)*comb(d,k) for d in range(k,2*r+1)) for k in range(2*r+1)]
    assert c == [(-1)**k*v for k,v in enumerate(a)]
    assert sum(c)==1 and sum(a)<=2**(7*r)
    # Scale both partition functions by 2**(240*r+1) to obtain integers.
    D=2**(240*r+1); d=2**(160*r)
    base=Counter({0:D})
    for j in range(m+1):
        base[j]+=1; base[-j]+=1
    A=base.copy(); B=base.copy()
    A[m]+=d; A[-m]+=d
    for k,v in enumerate(a):
        C=A if k%2 else B
        C[k-r]+=d*v; C[r-k]+=d*v
    K=sum(A.values())
    assert K==sum(B.values()) and all(A[j]>0 and B[j]>0 for j in range(-m,m+1))
    assert all(A[j]==A[-j] and B[j]==B[-j] for j in range(-m,m+1))
    diff={j:A[j]-B[j] for j in range(-m,m+1)}
    assert all(sum(w*j**s for j,w in diff.items())==0 for s in range(2*r+2))
    l1=sum(abs(w) for w in diff.values())
    assert l1*2**(72*r)<=K
    # Imaginary-axis uniform absolute deviation from baseline is <1 before normalization.
    assert sum(a)+1<=2**(8*r)
    assert (2**(8*r))*2**(160*r+1)+2*(m+1)<D
    return a,A,B,K,l1,D


def verify_chain(r,a,A,B,D):
    # Exact compressed transfer-matrix enumeration: each permitted wall fixes all bits.
    # On-site roots telescope over complete blocks. Use rational block weights exactly.
    mp.mp.dps=80
    L=300*r
    R=[Fraction(a[k+1],a[k]) for k in range(2*r)]
    logs=[mp.log(mp.mpf(v.numerator)/v.denominator) for v in R]
    lengths=[max(1,int(mp.ceil(2*abs(v)))) for v in logs]
    assert sum(lengths)<10*r and sum(lengths)<L
    base_log=mp.log(mp.mpf(a[0])*mp.power(2,-80*r-1))/L
    assert abs(base_log)<mp.mpf('.19')
    assert all(abs(base_log+v/l)<1 for v,l in zip(logs,lengths))
    assert (240*r+1)*mp.log(2)/L<mp.mpf('.57')
    wallpos=[0]
    for l in lengths: wallpos.append(wallpos[-1]+l)
    assert len(set(wallpos))==2*r+1
    lowweight=Fraction(a[0],2**(80*r+1))
    # Enumerate charge-bearing sites by their marked positions, not the formula k-r.
    marks=[t+1 for t in wallpos[:-1]]
    outA=Counter({0:Fraction(1)}); outB=outA.copy()
    for j in range(4*r+1):
        for sg in (-1,1):
            for out in (outA,outB): out[sg*j]+=Fraction(1,2**(240*r+1))
    for sg in (-1,1): outA[sg*4*r]+=Fraction(1,2**(80*r+1))
    for k,t in enumerate(wallpos):
        charge=sum(int(pos<=t)-int(i<r) for i,pos in enumerate(marks))
        assert charge==k-r
        out=outA if k%2 else outB
        for sg in (-1,1): out[sg*charge]+=lowweight
        if k<2*r: lowweight*=R[k]
    assert all(outA[j]*D==A[j] and outB[j]*D==B[j] for j in range(-4*r,4*r+1))
    return sum(lengths), float(max(abs(base_log),*(abs(base_log+v/l) for v,l in zip(logs,lengths))))


def physical(r,A,B,K):
    mp.mp.dps=max(100,30*r)
    def data(C):
        mass=mp.fsum(mp.mpf(w)*mp.exp(30*j) for j,w in C.items())
        deriv=mp.fsum(mp.mpf(w)*j*mp.exp(30*j) for j,w in C.items())
        return mp.log(mass/K)/(8000*r), deriv/mass/(400*r)
    pA,nA=data(A); pB,nB=data(B)
    assert pA-pB>mp.mpf('.0075') and nA-nB>mp.mpf('.0098')
    return {k:mp.nstr(v,18) for k,v in zip(('p_A','p_B','p_gap','n_A','n_B','n_gap'),(pA,pB,pA-pB,nA,nB,nA-nB))}


def main():
    rows=[]
    for r in range(1,81):
        a,A,B,K,l1,D=canonical(r)
        blocks,energy=verify_chain(r,a,A,B,D)
        row={'r':r,'matched_derivatives':2*r+1,'chain_sites':300*r,'low_block_sites':blocks,
             'max_low_onsite_energy':energy,'log10_tv_upper':- (72*r+1)*0.3010299956639812}
        if r in (1,2,4,8,16,32,64,80): row.update(physical(r,A,B,K))
        rows.append(row)
    out=Path(__file__).with_name('moment_results.json')
    out.write_text(json.dumps(rows,indent=2)+'\n')
    print('PASS: 80 sizes, exact canonical coefficient identity, all matched derivatives, TV bound, all-charge positivity and exact compressed local-chain enumeration.')
    print('PASS: 8 high-precision real-density benchmarks (analytic bounds proved separately).')
    for row in rows:
        if 'p_gap' in row: print(f"r={row['r']:2d}: pressure gap {row['p_gap']}, density gap {row['n_gap']}, log10 TV bound {row['log10_tv_upper']:.3f}")

if __name__=='__main__':main()
