from fractions import Fraction as F
v=F(3,400); G=F(16,5); M=F(13,10); upper_root=F(1141,1000)
assert upper_root**2>M
Delta_lower=(G-upper_root)**2-M
assert Delta_lower>F(29,10)
ratio=(1+v/F(29,10))**3/(1+F(15,8)*F(9,10)*v)
assert ratio<1
print('Exact upper bound on coarse-grid false positive:',ratio,float(ratio))
