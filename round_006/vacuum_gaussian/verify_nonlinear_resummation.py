#!/usr/bin/env python3
"""Exact regulated Gaussian norm insertion; not a renormalized completion.

This compares two positive finite-regulator Gaussian covariances. The finite
winding contraction alone has a negative normal component and is not used as
a probability covariance. Its formal Wick series cannot replace this integral
without specifying composite-operator matching.
"""
from pathlib import Path
import hashlib
import json
import mpmath as mp
import sympy as s

HERE=Path(__file__).resolve().parent
mp.mp.dps=55
checks=[]
C=3*mp.zeta(5)/(4*mp.pi**2)
N=2*C/mp.mpf('.8')
L=mp.mpf(1)
v=1/L


def norm_expectation(a,b,mean):
    """Four tangent variances a, one normal variance b, normal mean mean."""
    assert a>=0 and b>=0
    def integrand(u):
        if not u:return 4*a+b+mean**2
        t=u*u
        log_mgf=(-2*mp.log1p(2*a*t)-mp.log1p(2*b*t)/2
                 -mean**2*t/(1+2*b*t))
        return -mp.expm1(log_mgf)/(u*u)
    scale=1/mp.sqrt(4*a+b+mean**2)
    return mp.quad(integrand,[0,scale,1,mp.inf])/mp.sqrt(mp.pi)


# Independent formulas: noncentral chi in five dimensions, then a folded
# one-dimensional normal. These are not refits of the integral implementation.
sigma=mp.mpf('.7')
mean=mp.mpf('1.3')
iso=norm_expectation(sigma*sigma,sigma*sigma,mean)
iso_exact=(mp.sqrt(2)*sigma*mp.gamma(3)/mp.gamma(mp.mpf('2.5'))
           *mp.hyp1f1(-mp.mpf('.5'),mp.mpf('2.5'),-mean**2/(2*sigma**2)))
assert abs(iso-iso_exact)<mp.mpf('1e-48')
checks.append('integral_matches_independent_noncentral_chi_formula')
folded=norm_expectation(mp.mpf(0),sigma*sigma,mean)
folded_exact=(sigma*mp.sqrt(2/mp.pi)*mp.exp(-mean**2/(2*sigma**2))
              +mean*mp.erf(mean/(mp.sqrt(2)*sigma)))
assert abs(folded-folded_exact)<mp.mpf('1e-48')
checks.append('integral_matches_independent_folded_normal_formula')
assert abs(norm_expectation(0,0,mean)-mean)<mp.mpf('1e-48')
checks.append('integral_matches_zero_variance_limit')


def tails(cut):
    def total(alpha):
        return sum(mp.gammainc(alpha,w*w*cut*cut/4,mp.inf)/w**5
            for w in range(1,21))/(mp.gamma(mp.mpf('2.5'))*mp.zeta(5))
    tw=total(mp.mpf('2.5'))
    tq=2*total(mp.mpf('3.5'))
    # For omitted w>=21, the incomplete gamma is decreasing and sum w^-5
    # is bounded by the integral starting at 20.
    remainder=(mp.gammainc(mp.mpf('3.5'),21**2*cut**2/4,mp.inf)
      /(mp.gamma(mp.mpf('2.5'))*mp.zeta(5))/(4*20**4))*2
    return tw,tq,remainder


rows=[]
for cutoff in [3,5,8,10,20]:
    cut=mp.mpf(cutoff)
    tw,tq,remainder=tails(cut)
    a0=cut**5/(5*N*(4*mp.pi)**mp.mpf('2.5'))
    aw=C/(N*L**5)*(1-tw)
    bw=C/(N*L**5)*(-4-tw+tq)
    aa,bb=a0+aw,a0+bw
    assert aa>0 and bb>0 and bw<0
    actual=norm_expectation(aa,bb,v)
    uncompact=norm_expectation(a0,a0,v)
    delta=actual-uncompact
    # Couple the two Gaussians to the same five independent unit normals and
    # use the norm's 1-Lipschitz property followed by Cauchy-Schwarz.
    bound=mp.sqrt(4*(mp.sqrt(aa)-mp.sqrt(a0))**2
                  +(mp.sqrt(bb)-mp.sqrt(a0))**2)
    assert abs(delta)<bound
    assert remainder<mp.mpf('1e-400')
    rows.append({'cutoff_times_L':cut,'a_uncompact':a0,
      'a_winding':aw,'b_winding':bw,'a_total':aa,'b_total':bb,
      'bare_compact_mean_norm':actual,'bare_uncompact_mean_norm':uncompact,
      'bare_difference':delta,'rigorous_coupling_bound':bound,
      'positive_series_remainder_bound':remainder,
      'interpretation':'bare regulated composite difference, not a matched renormalized source'})
checks.append('all_five_total_covariances_positive_while_winding_normal_part_negative')
checks.append('all_five_exact_integrals_satisfy_independent_Lipschitz_bound')
checks.append('incomplete_gamma_series_tail_bounded')
assert all(rows[i+1]['bare_compact_mean_norm']>rows[i]['bare_compact_mean_norm']
           for i in range(len(rows)-1))
assert all(rows[i+1]['rigorous_coupling_bound']<rows[i]['rigorous_coupling_bound']
           for i in range(1,len(rows)-1))
checks.append('bare_UV_growth_and_decreasing_large_cutoff_difference_bound')

# The old local Wick coefficients are a separate formal, subtracted expansion.
q,pp,eps=s.symbols('q pp eps')
fourth=s.series(s.sqrt((1+eps*q)**2+eps**2*pp),eps,0,5).removeO().expand().coeff(eps,4)
assert s.simplify(fourth-q*q*pp/2+pp*pp/8)==0
aa,bb=s.symbols('a b')
wick4=2*aa*bb-3*aa**2
assert s.simplify(wick4.subs(bb,-4*aa)+11*aa**2)==0
checks.append('formal_subtracted_quartic_coefficient_remains_minus_eleven')
formal=[mp.mpf(1),2*C/N,-11*(C/N)**2,180*(C/N)**3]

# A concrete open set outside a strict Lorentzian spacelike-gradient domain.
# This is a support statement about a proposed full-support real Gaussian
# contour, not a probability law for the Lorentzian quantum vacuum.
box_upper=s.Rational(11,10)**2+3*s.Rational(1,10)**2-2**2
assert box_upper==-s.Rational(69,25)<0
checks.append('full_support_real_derivatives_include_open_timelike_box')


def convert(o):
    if isinstance(o,dict):return {k:convert(vv) for k,vv in o.items()}
    if isinstance(o,(tuple,list)):return [convert(vv) for vv in o]
    if isinstance(o,mp.mpf):return mp.nstr(o,42)
    return o


result={'date':'2026-12-11','checks_passed':len(checks),'checks':checks,
  'status':'exact positive-covariance regulated insertion; renormalized original theory unresolved',
  'parameters':{'C':C,'N':N,'L':L,'background_norm':v},
  'independent_limit_checks':{'noncentral_chi_difference':iso-iso_exact,
                              'folded_normal_difference':folded-folded_exact},
  'bare_regulated_table':rows,
  'formal_winding_only_series_terms_through_three_loops':formal,
  'timelike_open_box_upper_bound_in_units_background_squared':str(box_upper),
  'scope_limits':[
    'The proper-time cutoff covariance is positive, but no claim is made that this nonlocal regulator itself satisfies reflection positivity.',
    'A finite difference of bare composite expectations is not the renormalized global source used in the earlier dimensional-subtraction expansion.',
    'The entire composite-operator matching prescription is additional input.',
    'No correct Lorentzian contour enforcing the original foliation domain has been constructed.',
    'The result neither repairs nor disproves every possible renormalized foliation theory.'],
  'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(HERE/'nonlinear_resummation_results.json').write_text(json.dumps(convert(result),indent=2)+'\n')
print(f'PASS {len(checks)} exact and numerical checks')
print('Proper-time Gaussian insertion evaluated with positive total covariance.')
for row in rows:
    print('Lambda L='+str(int(row['cutoff_times_L']))
          +': bare mean='+mp.nstr(row['bare_compact_mean_norm'],15)
          +', bare compact-minus-uncompact='+mp.nstr(row['bare_difference'],15))
print('These bare differences do not determine the matched renormalized source.')
