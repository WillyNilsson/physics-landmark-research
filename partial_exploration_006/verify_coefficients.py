"""Exact scalar checks for the integrated trace coefficient and example."""
from fractions import Fraction as F
import sympy as s
from pathlib import Path
import json
# Above-barrier WKB cross-check (not required in the general microlocal proof):
x,E=s.symbols('x E',real=True)
p=s.Function('p')(x); c=s.Function('c')(x); h=s.symbols('h')
P=p+h*h*c
res=P**2-p**2+h*h*(s.diff(P,x,2)/(2*P)-3*s.diff(P,x)**2/(4*P**2))
coef=s.series(res,h,0,3).removeO().coeff(h,2)
cval=-s.diff(p,x,2)/(4*p**2)+3*s.diff(p,x)**2/(8*p**3)
assert s.simplify(coef.subs(c,cval))==0
assert s.simplify(cval+s.diff(p,x)**2/(8*p**3)+s.diff(s.diff(p,x)/(4*p**2),x))==0
# Second-order integrated Weyl coefficient.
assert -F(1,4)+F(1,12)+F(1,12)==-F(1,12)
assert F(1,12)*F(2,8)*F(1,2)==F(1,96)
# Example with four distinct nonorthogonal Fourier directions.
a=[F(1,5),F(3,20),F(1,10),F(1,5)]
grad=sum(a_i*a_i*r for a_i,r in zip(a,[1,1,1,3]))/2
assert 1-sum(a)==F(7,20) and 1+sum(a)==F(33,20)
assert grad==F(77,800) and F(13,10)**2>F(33,20)
Clo=grad/(96*10*F(13,10)); assert Clo>F(77,1000000)
# A discrete analog of the kink smoothing moment identity, with exact quadrature.
# weights sum to 1; first and second moments vanish. Nontrivial signed weights.
x=[-2,-1,0,1,2]; w=[F(1,12),-F(1,3),F(3,2),-F(1,3),F(1,12)]
assert sum(w)==1 and sum(a*b for a,b in zip(w,x))==0 and sum(a*b*b for a,b in zip(w,x))==0
k=lambda r:sum(a*max(0,b-r) for a,b in zip(w,x))-max(0,-r)
assert k(-3)==k(3)==0
area=sum((k(a)+k(b))*(b-a)/2 for a,b in zip(x,x[1:]))
assert area==0 and any(k(z)!=0 for z in x)
result={'wkb_residual_second_order':'0','integrated_weyl_coefficient':'-1/12','gradient_deficit_coefficient_without_pi_squared':'1/96','nonseparable_example_mean_squared_gradient':str(grad),'coefficient_lower_bound':str(Clo),'signed_kink_kernel_area':str(area)}
print(json.dumps(result,indent=2));Path(__file__).with_name('exact_checks.json').write_text(json.dumps(result,indent=2)+'\n')
