#!/usr/bin/env python3
"""Exact rational threshold certificates; SciPy quadratures are diagnostics."""
from fractions import Fraction as F
from math import factorial, log, sqrt
from scipy.integrate import quad
assert 2*(F(1,3)+F(1,3)**3/3)>F(11,16)
assert F(63,320)<F(1,5) and F(25,128)<F(1,5)
assert F(9,10)**2>F(4,5)
assert sum(F(7,10)**i/factorial(i) for i in range(4))>2
assert sum(F(6)**i/factorial(i) for i in range(7))>200
def cert(R,g,m0):
    assert 1<R<g and 3*R*R<g*g and g<2*R
    lo,hi=g-R,g+R
    P=lambda q:(R*R-g*g)*q*q/2+2*g*q**3/3-q**4/4
    Iin=(P(R)-P(lo))/(4*g*(R*R-1))
    A=(R*R-(g-1)**2)/2; B=(R*R-(g+1)**2)/2
    assert A>=0 and B<=0 and lo>0 and hi>R
    T=lambda q:-q*q/2+2*g*q
    arg1=(hi-1)/(R-1);arg2=(hi+1)/(R+1)
    x=(arg2-1)/(arg2+1)
    low=2*sum(x**(2*i+1)/(2*i+1) for i in range(5))
    power=0
    while 2**power<arg1:power+=1
    bound=Iin+(T(hi)-T(R)+A*F(7,10)*power+B*low)/(4*g)+(R-g/2)/2
    assert bound>0 and (5*bound)**2<m0
    actual=Iin+(T(hi)-T(R)+A*log(float(arg1))+B*log(float(arg2)))/(4*g)+(R-g/2)/2
    num=quad(lambda q:float(q*(R*R-(q-g)**2)/(4*g*max(q*q-1,R*R-1))),float(lo),float(hi),points=[float(R)])[0]+float((R-g/2)/2)
    assert abs(float(actual)-num)<1e-10
    print("G",g,"R",R,"mean >=",m0,"bound",float(bound))
for case in [(F(1001,1000),F(399,200),F(67,100)),(F(1003,1000),F(199,100),F(3,4)),(F(201,200),F(99,50),F(9,10)),(F(1007,1000),F(79,40),F(49,50))]:
    cert(*case)
R=F(101,100);g=F(199,100);x=F(199,601)
low=2*(x+x**3/3+x**5/5);T=lambda q:-q*q/2+2*g*q
cap=F(9,1600)+(T(F(3))-T(R)+F(1,50)*6-F(99,25)*low)/(4*g)
assert cap<F(69,400) and cap+(R-g/2)/2<F(9,50)
def correction(m,v):
    def f(r):
        if r==0 or r==1:return 0.
        lo=(1-r)*(3-r);hi=(1+r)*(3+r);s=r*r-m
        if s<=0:return r*v*log(hi/lo)/8
        end=min(hi,v/s)
        if end<=lo:return 0.
        return r*(v*log(end/lo)-s*(end-lo))/8
    return quad(f,0,1,points=[sqrt(m),m**.25],epsabs=1e-10,limit=150)[0]
mx=(0.,0.)
for i in range(1,400):
    m=i/400;v=m*(1-m);ratio=correction(m,v)/(v*sqrt(m))
    assert ratio<.2
    mx=max(mx,(ratio,m))
print("PASS: exact threshold certificates; 399 numerical quadratures; maximum normalized correction",mx)
