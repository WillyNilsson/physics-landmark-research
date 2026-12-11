#!/usr/bin/env python3
"""Ordinary-radion stress test of the round-001 conditional potential.

This assumes a standard circle radion with positive canonical kinetic term
and minimally Jordan-coupled pressureless matter. It does NOT apply to the
exact projectable-lapse theory, where the radius has no local 4D fluctuation.
The numerical interval certificate is conditional on mpmath.iv, not Lean.
"""
from pathlib import Path
import json
import math
from fractions import Fraction
import mpmath
from mpmath import mp, iv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

mp.dps=80
iv.dps=70
A="1e-40"
R="1.00649800458406713214808965898563177187581488"
a,r=mp.mpf(A),mp.mpf(R)
ai,ri=iv.mpf(A),iv.mpf(R)


def polynomial(y,k):
    if k==0:return 1+y+y*y/3
    if k==1:return -(y+y*y)/3
    if k==2:return (y*y-y-1)/3
    if k==3:return (-y*y+3*y)/3
    if k==4:return (y*y-5*y+3)/3
    raise ValueError(k)


def c(y,k):
    return sum(mp.exp(-n*y)*polynomial(n*y,k)/mp.mpf(n)**(5-k)
               for n in range(1,9))


def d(y,k):
    return 2*r**k*c(r*y,k)-c(y,k)


def falling(p,k):
    out=1
    for j in range(k):out*=p-j
    return out


def v(y,k=0):
    return a*falling(-9,k)*y**(-9-k)+sum(
        math.comb(k,j)*falling(-6,k-j)*y**(-6-k+j)*d(y,j)
        for j in range(k+1))


# For every k<=4, the n>=2 winding tail has terms
# exp(-n*y)*n^(k-5)*p_k(n*y).
# On 109<=y<=116 all polynomial coefficients have absolute values <=2.
# Each power n^(k-5+j), j<=2, is <=n. Thus a common upper bound is
# 2*(1+116+116^2)*sum_{n>=2} n*exp(-109*n).
q=iv.exp(iv.mpf(-109))
tail_bound=2*(1+116+116**2)*q*q*(2-q)/(1-q)**2
assert tail_bound<iv.mpf("1e-80")
tail=iv.mpf(["-1e-80","1e-80"])


def ci(y,k):
    assert y>=109 and y<=116
    return iv.exp(-y)*polynomial(y,k)+tail


def di(y,k):
    return 2*ri**k*ci(ri*y,k)-ci(y,k)


def vi(y,k=0):
    return ai*falling(-9,k)*y**(-9-k)+sum(
        math.comb(k,j)*falling(-6,k-j)*y**(-6-k+j)*di(y,j)
        for j in range(k+1))


x0=mp.findroot(lambda x:v(x,1)/mp.mpf("1e-59"),(mp.mpf("109.69"),mp.mpf("109.70")))
v0=v(x0)
xbar=mp.findroot(lambda x:v(x,1)/mp.mpf("1e-59"),(mp.mpf("113.59"),mp.mpf("113.62")))
def fold_function(x):return mp.mpf("1.5")*v(x,1)+x*v(x,2)
xc=mp.findroot(lambda x:fold_function(x)/mp.mpf("1e-59"),
               (mp.mpf("110.58"),mp.mpf("110.60")))
def rho(x):return 2*x**mp.mpf("1.5")*v(x,1)/(mp.sqrt(x0)*v0)
rho_critical=rho(xc)
mass_ratio=mp.sqrt(2*x0*x0*v(x0,2)/v0)

# Certify the baseline minimum tightly enough that density normalization is
# also enclosed, rather than treating a floating-point root as exact.
x0lo="109.6966092950723560453960483159"
x0hi="109.6966092950723560453960483161"
X0=iv.mpf([x0lo,x0hi])
assert vi(iv.mpf(x0lo),1)<0 and vi(iv.mpf(x0hi),1)>0
assert vi(X0,2)>0
V0=vi(X0)
assert V0>0
M=iv.sqrt(2*X0**2*vi(X0,2)/V0)

# At a stationary point of v/v0 + rho*sqrt(x0/x), the curvature has
# the sign of F(x)=3*v'(x)/2 + x*v''(x).
# Rho'(x)=2*sqrt(x)*F(x)/(sqrt(x0)*v0).
def Fi(x):return iv.mpf("1.5")*vi(x,1)+x*vi(x,2)
def Fpi(x):return iv.mpf("2.5")*vi(x,2)+x*vi(x,3)
xclo="110.5900696916313"
xchi="110.5900696916314"
XC=iv.mpf([xclo,xchi])
assert Fi(iv.mpf(xclo))>0
assert Fi(iv.mpf(xchi))<0
assert Fpi(XC)<0
assert vi(XC,1)>0
RC=2*XC**iv.mpf("1.5")*vi(XC,1)/(iv.sqrt(X0)*V0)
assert RC>382 and RC<384
assert M>353 and M<354

# Independent high-precision finite-density checks track the branch and
# classify stationary points. They do not prove global absence of roots.
sampled=[]
for density in [0,50,100,200,300,380]:
    target=mp.mpf(density)
    if density==0:
        xmin,xmax=x0,xbar
    else:
        f=lambda x:rho(x)-target
        xmin=mp.findroot(f,(x0,xc),solver="anderson")
        xmax=mp.findroot(f,(xc,xbar),solver="anderson")
    curv=lambda x:(v(x,2)/v0
                  +mp.mpf(3)/4*target*mp.sqrt(x0)/x**mp.mpf("2.5"))
    assert curv(xmin)>0 and curv(xmax)<0
    sampled.append({"rho_star_over_vacuum":density,
                    "minimum_x":mp.nstr(xmin,35),
                    "maximum_x":mp.nstr(xmax,35),
                    "minimum_curvature":mp.nstr(curv(xmin),25),
                    "maximum_curvature":mp.nstr(curv(xmax),25)})

# Convention: phi=sqrt(3/2)*M4*ln(x/x0), A=exp(-phi/(sqrt(6)*M4)).
# Scalar-force enhancement = 2 beta^2 = 1/3; PPN gamma=(1-alpha)/(1+alpha).
beta_squared=mp.mpf(1)/6
force_ratio=2*beta_squared
gamma=(1-force_ratio)/(1+force_ratio)
assert (1-Fraction(1,3))/(1+Fraction(1,3))==Fraction(1,2)
assert abs(gamma-mp.mpf("0.5"))<mp.mpf("1e-70")

# A chosen benchmark H_DE=70 km/s/Mpc is for converting units only.
# It is not a new Hubble measurement or a fitted cosmological prediction.
Mpc_m=mp.mpf("3.0856775814913673e22")
H=mp.mpf(70000)/Mpc_m
hbar_eVs=mp.mpf("6.582119569e-16")
mass_eV=mass_ratio*H*hbar_eVs
range_mpc=mp.mpf(299792458)/(mass_ratio*H)/Mpc_m

xx=np.linspace(109.1,114.4,650)
def vf_float(y):
    rr=float(r)
    def cf(t):return np.exp(-t)*(1+t+t*t/3)
    return float(a)/y**9+(2*cf(rr*y)-cf(y))/y**6
ww=vf_float(xx)/float(v0)
aa=np.sqrt(float(x0)/xx)
fig,ax=plt.subplots(figsize=(10.8,5.7))
for density,color in [(0,"#496b89"),(100,"#279e90"),(float(rho_critical),"#c07b23"),(500,"#b84b52")]:
    label=f"density / vacuum energy = {density:.0f}"
    ax.plot(xx,ww+density*(aa-1),label=label,color=color,lw=2)
ax.axvline(float(x0),color="0.5",ls=":",lw=1)
ax.set(xlabel="Dimensionless circumference x = mL",
       ylabel="Effective potential / vacuum energy\n(constant matter offset removed)",
       title="Ordinary-radion completion: density removes the selected local minimum")
ax.legend(frameon=False)
ax.grid(alpha=.15)
fig.tight_layout()
fig.savefig(Path(__file__).with_name("radion_density_response.png"),dpi=180)
plt.close(fig)

result={
 "status":"Checks passed; conditional ordinary-radion obstruction, not PC-109 solution",
 "assumptions":["Standard circle radion with positive kinetic term",
                "Massive matter minimally coupled to Jordan metric",
                "The exact round-001 trial potential",
                "Homogeneous conserved Einstein-frame density for the fold test"],
 "does_not_apply_to":"Exact projectable-lapse theory without a local radius field",
 "parameters":{"a":A,"r":R},
 "mpmath_version":mpmath.__version__,
 "tail_bound":str(tail_bound),
 "tail_budget_per_derivative":str(tail),
 "intervals":{"baseline_x":[x0lo,x0hi],"baseline_energy":str(V0),
              "fold_x":[xclo,xchi],"F_left":str(Fi(iv.mpf(xclo))),
              "F_right":str(Fi(iv.mpf(xchi))),"F_prime":str(Fpi(XC)),
              "critical_density_ratio":str(RC),"mass_over_H_DE":str(M)},
 "point_estimates":{"x0":mp.nstr(x0,55),"v0":mp.nstr(v0,55),
                    "barrier_x":mp.nstr(xbar,45),
                    "barrier_energy_ratio":mp.nstr(v(xbar)/v0,35),
                    "fold_x":mp.nstr(xc,45),
                    "critical_density_ratio":mp.nstr(rho_critical,35),
                    "mass_over_H_DE":mp.nstr(mass_ratio,35),
                    "canonical_fold_displacement_over_M4":mp.nstr(mp.sqrt(mp.mpf(3)/2)*mp.log(xc/x0),30)},
 "branch_samples":sampled,
 "unscreened_predictions":{"scalar_to_Newton_force":"1/3","PPN_gamma":"1/2"},
 "unit_conversion_benchmark":{"H_DE_km_s_Mpc":70,
                               "mass_eV":mp.nstr(mass_eV,25),
                               "Compton_range_Mpc":mp.nstr(range_mpc,25)},
 "limitations":["Local saddle-node, not proof of global uniqueness or all-density absence of other branches",
                "No stellar or spatial-gradient screening solution was computed",
                "Fifth-force exclusion is for the stated unscreened matter coupling",
                "No derivation of the assumed potential from a complete theory"]}
out=Path(__file__).with_name("radion_matter_results.json")
out.write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
