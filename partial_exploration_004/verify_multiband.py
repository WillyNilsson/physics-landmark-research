#!/usr/bin/env python3
"""Exact rational upper certificates for a many-band Fourier criterion.
No floating point is used in acceptance decisions. Logarithms bounded via atanh series.
"""
from fractions import Fraction as F
from math import isqrt, ceil
import json
from pathlib import Path
SCALE=10**9
def log_unit_hi(y,N=9):
    assert 1<=y<=2
    z=(y-1)/(y+1)
    return 2*sum(z**(2*i+1)/(2*i+1) for i in range(N))+2*z**(2*N+1)/((2*N+1)*(1-z*z))
LOG2=log_unit_hi(F(2))
def log_hi(x):
    assert x>=1,x
    k=0
    while x>2:
        x/=2;k+=1
    return F(ceil(SCALE*(k*LOG2+log_unit_hi(x))),SCALE)
def bound_interval(gL,gU,m0,n=128):
    assert 1<gL<=gU<=2 and 0<m0<1
    d=1-m0
    L=max(2-gL*gL/2,2*d)
    low=(L+2*d*log_hi(2*L/d))/(16*gL)
    K=10000
    r0=min(gL-1,F(isqrt((m0*K*K).numerator//(m0*K*K).denominator),K))
    if r0*r0==m0:r0-=F(1,K)
    assert 0<r0<=gL-1 and r0*r0<m0
    A=gU*gU+m0-1;B=gL*gL+m0-1
    part1=F(0)
    for i in range(1,n+1):
        r=r0*i/n;prev=r0*(i-1)/n
        den=B-2*gL*r
        assert den>0
        part1+=(r*r-prev*prev)*log_hi((A+2*gU*r)/den)
    t=m0-r0*r0
    part2=t*(1+log_hi((A+2*gU)/t))
    part3=d*(1+log_hi(((gU+1)**2-1+d)*2/d))
    cross=(part1+part2+part3)/(8*gL)
    return low+cross
def verify(g0,m0,step=F(1,100),n=128):
    res=[];g=g0
    while g<2:
        hi=min(F(2),g+step);b=bound_interval(g,hi,m0,n)
        res.append((g,hi,b));g=hi
    mx=max(res,key=lambda row:row[2]);b=mx[2]
    return {'g0':str(g0),'m0':str(m0),'max_bound':float(b),'bound_exact':str(b),'worst_g':str(mx[0]),'sufficient':(5*b)**2<m0,'intervals':len(res),'r_bins':n}
if __name__=='__main__':
    cases=[(F('1.71'),F('.99999')),(F('1.73'),F('.999')),(F('1.75'),F('.995')),(F('1.78'),F('.99')),(F('1.8'),F('.98')),(F('1.85'),F('.95')),(F('1.9'),F('.9')),(F('1.95'),F('.85'))]
    rows=[verify(g,m,step=F(1,200),n=128) for g,m in cases]
    for row in rows:print(row)
    assert all(r['sufficient'] for r in rows)
    Path(__file__).with_name('multiband_certificates.json').write_text(json.dumps(rows,indent=2)+'\n')
