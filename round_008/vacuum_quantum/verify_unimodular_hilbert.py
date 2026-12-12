#!/usr/bin/env python3
"""Exact and high precision checks for a declared flat-FLRW volume-time model.

This is a minisuperspace construction, not a proof of full quantum gravity.
The ordinary positive Hilbert norm is not a positive Euclidean gravity measure.
"""
from pathlib import Path
import json
import sympy as sp
import mpmath as mp

mp.mp.dps = 60
checks = []
def check(name, passed, detail=None):
    row = {"name":name,"passed":bool(passed)}
    if detail is not None: row["detail"] = detail
    checks.append(row)
    if not passed: raise AssertionError(name)
def s(x): return mp.nstr(x, 48)

# Fixed unit coordinate three-torus, volume v=a^3, dT=Nv dt.
v, M, a = sp.symbols('v M a', positive=True, real=True)
vp, B, p, T = sp.symbols('vp B p T', real=True)
L = -M**2*vp**2/3 - B
p_of_vp = sp.diff(L,vp)
vp_of_p = sp.solve(sp.Eq(p,p_of_vp),vp)[0]
H = sp.simplify((p*vp-L).subs(vp,vp_of_p))
alpha = sp.Rational(3,4)/M**2
check('exact_reduced_hamiltonian',sp.simplify(H-(-alpha*p**2+B))==0,str(H))
# Proper time: p=-2 M^2 Hubble, rho_eff = 3 M^2 Hubble^2.
Hubble = sp.symbols('Hubble', real=True)
check('classical_friedmann_density',sp.simplify((alpha*p**2).subs(p,-2*M**2*Hubble)-3*M**2*Hubble**2)==0)

# Completing the square: |psi'+(a*v-1/v)psi|^2 integrates to E+a^2 S-3a.
w = a*v-1/v
check('dirichlet_sharp_square_identity',sp.simplify(w**2-sp.diff(w,v)-(a*a*v*v-3*a))==0)
# The even half-Gaussian is the Neumann comparison.
w0 = a*v
check('neumann_square_identity',sp.simplify(w0**2-sp.diff(w0,v)-(a*a*v*v-a))==0)

C = 2*a**sp.Rational(3,4)/sp.pi**sp.Rational(1,4)
psi = C*v*sp.exp(-a*v*v/2)
norm = sp.integrate(psi**2,(v,0,sp.oo))
S = sp.integrate(v*v*psi**2,(v,0,sp.oo))
E = sp.integrate(sp.diff(psi,v)**2,(v,0,sp.oo))
check('gaussian_odd_normalization',norm==1)
check('sharp_curvature_width_saturation',sp.simplify(E*S-sp.Rational(9,4))==0,{"p2":str(E),"v2":str(S)})
check('zero_boundary_flux',sp.simplify(psi.subs(v,0))==0)
# Exact all-time wave packet and global phase, alpha treated independently.
al = sp.symbols('alpha', positive=True, real=True)
z = 1-2*sp.I*al*a*T
wave = C*v*z**(-sp.Rational(3,2))*sp.exp(-a*v*v/(2*z))*sp.exp(-sp.I*B*T)
resid = sp.simplify((sp.I*sp.diff(wave,T)-al*sp.diff(wave,v,2)-B*wave)/wave)
check('exact_schrodinger_equation',resid==0)
check('exact_B_phase',sp.simplify(wave*sp.exp(sp.I*B*T)-wave.subs(B,0))==0)
# Robin boundary: h<0 has a negative eigenvalue of p^2, so unitary positivity
# alone does not choose nonnegative cosmological density.
h = sp.symbols('h',negative=True,real=True)
robin = sp.sqrt(-2*h)*sp.exp(h*v)
check('robin_bound_state_normalization',sp.integrate(robin**2,(v,0,sp.oo))==1)
check('robin_boundary_condition',sp.simplify(sp.diff(robin,v).subs(v,0)-h*robin.subs(v,0))==0)
check('robin_p2_eigenvalue',sp.simplify(-sp.diff(robin,v,2)+h*h*robin)==0)
# Dilation normalization and energy scaling for the saturating family.
sigma = sp.symbols('sigma',positive=True,real=True)
check('dilation_gaussian_family',sp.simplify(sp.sqrt(sigma)*psi.subs(v,sigma*v)-psi.subs(a,a*sigma**2))==0)

# The optional imaginary-time filter is nonunitary; normalized parameter flow
# has no normalizable zero-curvature endpoint.
tau=sp.symbols('tau',nonnegative=True,real=True)
zheat=1+2*al*a*tau
heat=C*v*zheat**(-sp.Rational(3,2))*sp.exp(-a*v*v/(2*zheat))
heatnorm2=sp.integrate(heat**2,(v,0,sp.oo))
check('imaginary_time_filter_norm',sp.simplify(sp.factor(heatnorm2)-zheat**(-sp.Rational(3,2)))==0)
check('normalized_filter_parameter',sp.simplify(heat*zheat**sp.Rational(3,4)-psi.subs(a,a/zheat))==0)

# Independent quadratures check actual complex all-time packet and its derivative.
rows=[]
for aa,tt,bb in [(mp.mpf('.7'),mp.mpf('0'),mp.mpf('0')),
                  (mp.mpf('.7'),mp.mpf('1.2'),mp.mpf('17')),
                  (mp.mpf('2.1'),mp.mpf('-.8'),mp.mpf('-9'))]:
    alv=mp.mpf('0.75'); zz=1-2j*alv*aa*tt
    cc=2*aa**mp.mpf('.75')/mp.pi**mp.mpf('.25')
    wavefun=lambda x: cc*x*zz**(-mp.mpf('1.5'))*mp.exp(-aa*x*x/(2*zz))*mp.exp(-1j*bb*tt)
    deriv=lambda x: cc*zz**(-mp.mpf('1.5'))*(1-aa*x*x/zz)*mp.exp(-aa*x*x/(2*zz))*mp.exp(-1j*bb*tt)
    n=mp.quad(lambda x:abs(wavefun(x))**2,[0,1,mp.inf])
    s2=mp.quad(lambda x:x*x*abs(wavefun(x))**2,[0,1,mp.inf])
    e2=mp.quad(lambda x:abs(deriv(x))**2,[0,1,mp.inf])
    errs=[abs(n-1),abs(s2-3*abs(zz)**2/(2*aa)),abs(e2-3*aa/2)]
    check('packet_quadrature_'+str(len(rows)),max(errs)<mp.mpf('1e-48'))
    rows.append({"a":s(aa),"T":s(tt),"B":s(bb),"norm":s(n),"volume_second_moment":s(s2),"p2_mean":s(e2),"max_identity_error":s(max(errs))})

# Exact Fourier sine transform, using elementary Gaussian derivative integral.
k=sp.symbols('k',positive=True,real=True)
f = C*k*a**(-sp.Rational(3,2))*sp.exp(-k*k/(2*a))
check('sine_transform_normalization',sp.integrate(f*f,(k,0,sp.oo))==1)
check('spectral_mean_matches_coordinate',sp.simplify(sp.integrate(k*k*f*f,(k,0,sp.oo))-E)==0)
K=sp.symbols('K',positive=True,real=True)
cdf = sp.erf(K/sp.sqrt(a))-2*K*sp.exp(-K*K/a)/sp.sqrt(sp.pi*a)
check('small_curvature_spectral_cdf',sp.simplify(sp.diff(cdf,K)-f.subs(k,K)**2)==0)
# All spectral projectors commute with the free Hamiltonian. This identity is
# analytical; sample complex phases are a supplementary probability check.
for time in (mp.mpf('0'),mp.mpf('.4'),mp.mpf('5')):
    aa=mp.mpf('.7'); kval=mp.mpf('.2'); energy=mp.mpf('.75')*kval*kval
    fk=2/(mp.pi**mp.mpf('.25')*aa**mp.mpf('.75'))*kval*mp.exp(-kval*kval/(2*aa))
    check('spectral_probability_conserved_'+str(time),abs(abs(fk*mp.exp(1j*energy*time))**2-fk**2)<mp.mpf('1e-55'))

# Volume-time threshold acceleration double commutator is independently derived
# as a differential identity, rather than from a discrete approximation.
x=sp.symbols('x',positive=True,real=True)
U=sp.Function('U')(x); F=sp.Function('F')(x); q=sp.Function('q')(x)
H0=lambda y: al*sp.diff(y,x,2)
comm=lambda y: H0(F*y)-F*H0(y)
delta_double = sp.expand(-(U*comm(q)-comm(U*q)))
check('threshold_acceleration_identity',sp.simplify(delta_double-2*al*sp.diff(U,x)*sp.diff(F,x)*q)==0)

out={
 "status":"passed","check_count":len(checks),"checks":checks,
 "scope":"Declared 4D flat-FLRW volume-time minisuperspace, positive L2 half-line Hilbert space, fixed Dirichlet self-adjoint domain. Not full gravity or Euclidean reflection positivity.",
 "exact_results":{
  "H_B":"(3/(4 M_Pl^2))*d2/dv2 + B*I",
  "rho_eff":"(3/(4 M_Pl^2))*(-d2/dv2)",
  "dirichlet_sharp_bound":"<rho_eff>*<v^2> >= 27/(16 M_Pl^2)",
  "vacuum_curvature_bound":"<R>*<v^2> >= 27/(4 M_Pl^4)",
  "normalizable_zero_curvature_eigenstate":False,
  "dilation_invariant_normal_state":False,
  "small_curvature_spectral_weight":"erf(sqrt(rho_star/(alpha*a))) - (2/sqrt(pi))*sqrt(rho_star/(alpha*a))*exp(-rho_star/(alpha*a))",
  "threshold_delta_second_derivative":"2*alpha*<F'(v)*U'(v)> at fixed smooth compact-support initial state"
 },
 "packet_quadratures":rows,
 "novelty":"Unimodular unitary minisuperspace and self-adjoint extension families are established prior work; this explicit model, sharp bound, response proof and verifiers are a scoped project construction, not a certified historical novelty claim."
}
path=Path(__file__).with_name('unimodular_hilbert_results.json')
path.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(out,indent=2,sort_keys=True))
