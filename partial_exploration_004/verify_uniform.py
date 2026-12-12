#!/usr/bin/env python3
from fractions import Fraction as F
N=27;G=1; volume=1;t=F(1,10**10);eps=t**3;nu=F(1,8)
pi_hi=F(22,7);pi_lo=F(3);A=4*pi_hi*F(3,2);D=4*pi_hi*N*N/G
R=N/(2*pi_lo)**3*(F(4,3)*volume*t+9*t*(A+D*31))
err=F(3,2)*eps/(48*pi_lo**2)
margin=nu/(96*pi_hi**2)
assert R+err<margin
print('PASS: uniform perturbation certificate')
print('epsilon <=',eps,'spectral remainder bound',float(R),'potential error bound',float(err),'quadratic margin lower bound',float(margin))
