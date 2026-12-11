#!/usr/bin/env python3
"""Independent high-precision Fermi-sphere quadratures (not interval certified)."""
import mpmath as mp
mp.mp.dps=55
def response(x):
    if x==1:return mp.mpf('0.5')
    return mp.mpf('0.5')+(1-x*x)/(4*x)*mp.log(abs((1+x)/(1-x)))
def cross_section(x):
    if x==1:return mp.mpf('0.5')
    f=lambda s:(1-s*s)/(4*x*(x+s))
    if x<1:return 1-x+mp.quad(f,[1-2*x,1])
    return mp.quad(f,[-1,1])
xs=[mp.mpf(i)/100 for i in range(1,201)]+[mp.mpf(10)**i for i in range(-6,7)]+[1+sign*mp.mpf(10)**(-i) for sign in (-1,1) for i in range(2,13)]
maxerr=mp.mpf(0)
for x in xs:
    y=response(x);z=cross_section(x);maxerr=max(maxerr,abs(y-z))
    assert abs(y-z)<mp.mpf('1e-35'),(x,y,z)
    assert 0<y<1 and 1-y>=min(x*x,1)/3-mp.mpf('1e-40')
print(f"PASS: {len(xs)} high-precision response quadratures; maximum discrepancy {mp.nstr(maxerr,8)}")
