#!/usr/bin/env python3
"""A positive-integral certificate for a scoped radiative scalar phase force.

This does not compute or bound a total strong angle. Exact rational matrix
identities plus outward-rounded elementary interval functions certify the
specified one-loop-Yukawa insertion into the one-loop fermion potential.
"""
from __future__ import annotations

from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path

import mpmath as mp
import sympy as sp

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
mp.mp.dps = 85
mp.iv.dps = 65


def ivq(x):
    x = Q(x)
    return mp.iv.mpf(x.numerator) / mp.iv.mpf(x.denominator)


def mpq(x):
    x = Q(x)
    return mp.mpf(x.numerator) / x.denominator


def bounds(x):
    return tuple(mp.mpf(v) for v in x._mpi_)


def interval_json(x):
    a, b = bounds(x)
    # nstr is display only. All assertions use exact interval endpoints.
    return {'lower_display': mp.nstr(a, 48), 'upper_display': mp.nstr(b, 48),
            'precision_decimal_digits': mp.iv.dps,
            'exact_binary_endpoints': [[int(v[0]), str(v[1]), int(v[2]), int(v[3])] for v in x._mpi_]}


def qmatrix_parameters():
    mh = Q('374.5152576900933')
    ratio = Q('5.619865660388614')
    eps = Q(1, 10)
    mf = Q(100000)
    f = eps * mf
    u02 = (ratio * mh)**2 * (1 + eps**2) / eps**2
    u2 = u02 / (1 - 2 * u02 / mf**2)
    d2 = mh**2 * (1 + 2 * u2 / mf**2)
    vh2 = Q(246)**2 / 2
    y1, y2 = Q('.00007462090719559042'), Q('.0003490076133471961')
    a1, a2 = vh2 * y1*y1*(1+eps**2), vh2 * y2*y2*(1+eps**2)
    m1m2 = vh2 * y1*y2*(1+eps**2)
    path = m1m2*f*f*u2*mf*mf
    b, c, off2 = f*f+mf*mf, d2+2*u2, 2*u2*mf*mf
    assert b > 0 and c > 0 and b*c-off2 > 0 and 0 < a1 < a2
    # The literal rounded matrix defines the prior model. No exact orthogonality
    # of its printed decimals is assumed.
    q = sp.Rational
    O = sp.Matrix([[q(x) for x in row] for row in [
        ['.9949214278820424','-.10065309676120304','.0005535824578989174'],
        ['.10058286340456901','.9939894882430653','-.04322019032381793'],
        ['.0037999908546732693','.04305637437905258','.9990654176253102']]])
    Yu = O*sp.diag(*map(q, ['.00000584','.00295','.8242']))*O.T
    Hu12 = Q((Yu*Yu.T)[0, 1])
    assert Hu12 < 0
    return dict(mf=mf, f=f, u2=u2, d2=d2, a1=a1, a2=a2,
                path=path, b=b, c=c, off2=off2, Hu12=Hu12)


def symbolic_certificate():
    t = sp.symbols('t', positive=True)
    a = sp.symbols('a0:5', positive=True)
    e = sp.symbols('e0:4', real=True, nonzero=True)
    J = sp.diag(*a)
    for i in range(4):
        J[i, i+1] = J[i+1, i] = e[i]
    T = t*sp.eye(5)+J
    # Cofactor at row 5, column 1 gives inverse entry (1,5).
    cofactor = T.cofactor(4, 0)
    assert sp.expand(cofactor-sp.prod(e)) == 0
    assert all((J**k)[0, 4] == 0 for k in range(4))
    assert sp.expand((J**4)[0, 4]-sp.prod(e)) == 0
    # Matrix division identity underlying the convergent logarithm integral.
    assert sp.simplify((J**2+t*J)*(sp.eye(5)) - (J+t*sp.eye(5))*J) == sp.zeros(5)
    x = sp.symbols('x', positive=True)
    assert sp.simplify(x**2/(x+t)-(x-t+t*t/(x+t))) == 0
    return {'five_site_cofactor': 'prod(e0,e1,e2,e3)',
            'endpoint_moments_zero_through': 3,
            'fourth_endpoint_moment_exact': True,
            'logarithm_division_identity': True,
            'proof': 'Cofactor plus the logarithm resolvent integral; polynomial degree <=3 has zero endpoint entry.'}


def poles(p):
    b, c, d = (ivq(p[k]) for k in ('b', 'c', 'off2'))
    gap = mp.iv.sqrt((b-c)**2+4*d)
    low, high = (b+c-gap)/2, (b+c+gap)/2
    assert bounds(low)[0] > 0
    return [low, b, high]


def rational_integral(poles_, numerator_power=0):
    """Integral_0^infty t^k/prod(t+p_j) dt for distinct positive p_j.

    All operations are outward-rounded. The identity follows by residues;
    polynomial growth is excluded by k <= number_of_poles-2.
    """
    n = len(poles_)
    assert 0 <= numerator_power <= n-2
    out = mp.iv.mpf(0)
    for i, x in enumerate(poles_):
        assert bounds(x)[0] > 0
        den = mp.iv.mpf(1)
        for j, y in enumerate(poles_):
            if i != j:
                diff = y-x
                lo, hi = bounds(diff)
                assert hi < 0 or lo > 0
                den *= diff
        coeff = (-x)**numerator_power / den
        out -= coeff*mp.iv.log(x)
    assert bounds(out)[0] > 0
    return out


def certify(p):
    hp = poles(p)
    path = ivq(p['path'])
    # Schur complement: t I <= S(t) <= t I + diag(a1,a2).
    upper = path*rational_integral(hp)
    lower = path*rational_integral([ivq(p['a1']), ivq(p['a2'])]+hp, 2)
    lo, hi = bounds(lower)[0], bounds(upper)[1]
    assert mpq('21252.6973') < lo < hi < mpq('21252.6975')
    pref = -18*ivq(p['Hu12'])/(16*mp.iv.pi**2)**2
    # F12 is negative and Hu12 negative, hence the two-loop scale slope is negative.
    slope_abs_lo, slope_abs_hi = pref*lower, pref*upper
    assert bounds(slope_abs_hi)[1] < mpq('0.000262691')
    return hp, lower, upper, {
        'minus_F12_lower_certificate': interval_json(lower),
        'minus_F12_upper_certificate': interval_json(upper),
        'simple_certified_GeV4_interval': ['21252.6973', '21252.6975'],
        'F12_sign': 'strictly negative for positive nonzero path parameters',
        'absolute_two_loop_phase_force_scale_slope_lower': interval_json(slope_abs_lo),
        'absolute_two_loop_phase_force_scale_slope_upper': interval_json(slope_abs_hi),
        'scale_variable': 'log(mu^2); fixed tree parameters; gaugeless g=0 phase slice',
        'slope_sign': 'negative at literal Yu benchmark',
        'absolute_slope_certified_upper_GeV4': '0.000262691',
        'sharp_chiral_limit': 'As both endpoint masses scale to zero, (-F12)/path approaches integral_0^infty dt/det(C+tI).',
    }


def uniform_box(p, hp):
    old = REPO/'round_007/strong_cp_vacuum_quality/potential_quality_results.json'
    data = json.loads(old.read_text())
    env = [Q(x) for x in data['basin']['componentwise_fractional_envelope_exact']]
    eh, ex, eu = Q('5.2431e-6'), Q('4.0962e-10'), Q('1.0672e-9')
    assert env[0] < eh and env[1] < ex
    # Triangle bound for |eta|-u, valid in the full coordinate box.
    assert max(env[3]+env[4], env[5]+env[6]) < eu
    u_upper = Q(22168)
    assert p['u2'] < u_upper*u_upper
    x2, u2 = 2*ex+ex*ex, 2*eu+eu*eu
    delta_f_row = p['f']**2*x2+u_upper*p['mf']*eu
    delta_d_row = p['d2']*x2+2*p['u2']*u2+2*u_upper*p['mf']*eu
    tau = max(delta_f_row, delta_d_row)
    # Hermitian perturbation has operator norm <= its maximum absolute row sum.
    lower_poles = [z-ivq(tau) for z in hp]
    assert min(bounds(z)[0] for z in lower_poles) > 0
    pmax = p['path']*(1+eh)**2*(1+ex)**2*(1+eu)**2
    Fmax = ivq(pmax)*rational_integral(lower_poles)
    betaVmax = 36*(-ivq(p['Hu12']))/(16*mp.iv.pi**2)**2*Fmax
    assert bounds(Fmax)[1] < mpq('21252.94')
    assert bounds(betaVmax)[1] < mpq('0.000525388')
    return {
        'classical_basin_result_sha256': hashlib.sha256(old.read_bytes()).hexdigest(),
        'fractional_radius_envelopes': {'H':str(eh),'X':str(ex),'eta_each':str(eu)},
        'heavy_block_perturbation_norm_GeV2_upper_exact': str(tau),
        'heavy_block_perturbation_norm_GeV2_upper_display': mp.nstr(mpq(tau), 30),
        'minus_F12_upper_entire_box': interval_json(Fmax),
        'certified_minus_F12_box_upper_GeV4': '21252.94',
        'beta_Yd_insertion_into_V1_odd_sine_coefficient_absolute_upper': interval_json(betaVmax),
        'certified_beta_insertion_box_upper_GeV4': '0.000525388',
        'scope': 'Renormalizable down fermion mass texture evaluated over the round007 classical-quality vacuum box, with fixed Yukawa couplings. This bounds the stated beta_Yd insertion into V1 only. It is not a full off-shell V2 Hessian, a quality-in-loop calculation, an RG trajectory, or theta.',
    }


def numerical_crosscheck(p, lower, upper):
    helper = REPO/'round_007/strong_cp_irreducible/verify_weak_flavor_reduction.py'
    spec = importlib.util.spec_from_file_location('prior_weak_for_resolvent', helper)
    old = importlib.util.module_from_spec(spec); spec.loader.exec_module(old)
    Mr, masses, up, O, R, S, V, Z, Y, U, N, v = old.parameters()
    H = Mr*Mr.T
    ids = [0,4,3,5,1]
    T = mp.matrix([[H[i,j] for j in ids] for i in ids])
    path = mp.fprod(T[i,i+1] for i in range(4))
    assert abs(path/mpq(p['path'])-1) < mp.mpf('1e-75')
    F = sum(R[0,j]*R[1,j]*masses[j]**4*(mp.log(masses[j]**2)-1) for j in range(6))
    assert bounds(lower)[0] < -F < bounds(upper)[1]
    q2_values = [mp.mpf('1'), mp.mpf('1e10'), mp.mpf('1e22')]
    Fscale = [sum(R[0,j]*R[1,j]*masses[j]**4*(mp.log(masses[j]**2/q2)-1)
                  for j in range(6)) for q2 in q2_values]
    assert max(abs(x-F) for x in Fscale) < mp.mpf('1e-54')
    mom_res = mp.mpf(0)
    for t in map(mp.mpf, ['0','1e-8','1e-3','1','1e6','1e10','1e16']):
        res = (T+t*mp.eye(5))**-1
        direct = path/mp.det(T+t*mp.eye(5))
        mom_res = max(mom_res, abs(res[0,4]-direct)/max(abs(direct),mp.mpf('1e-90')))
    assert mom_res < mp.mpf('1e-65')
    eig = mp.eigsy(T,eigvals_only=True)
    C = T[1:4,1:4]
    hc = mp.eigsy(C,eigvals_only=True)
    fun = lambda t: path*t*t/mp.fprod(t+x for x in eig)
    # Positive quadrature, different from the signed spectral evaluation.
    integral = mp.quad(fun, [0,eig[0],eig[1],hc[0],hc[1],hc[2],mp.inf])
    assert abs(integral+F) < mp.mpf('1e-55')
    bound_numeric = path*mp.quad(lambda t:1/mp.fprod(t+x for x in hc), [0,hc[0],hc[1],hc[2],mp.inf])
    assert bounds(upper)[0] <= bound_numeric <= bounds(upper)[1]
    # Do not rely on an old rounded scalar coefficient for the proof.
    slope = -18*mpq(p['Hu12'])*F/(16*mp.pi**2)**2
    return {'literal_full_mass_model_sha256':hashlib.sha256(helper.read_bytes()).hexdigest(),
            'F12_spectral_GeV4':mp.nstr(F,48),
            'minus_F12_positive_integral_GeV4':mp.nstr(integral,48),
            'scale_slope_GeV4':mp.nstr(slope,48),
            'heavy_only_upper_relative_excess':mp.nstr(bound_numeric/(-F)-1,35),
            'resolvent_identity_relative_residual':mp.nstr(mom_res,12),
            'spectral_vs_positive_quadrature_absolute_residual':mp.nstr(abs(integral+F),12),
            'log_scale_independence_residual':mp.nstr(max(abs(x-F) for x in Fscale),12),
            'methods':'Full 85-digit mass diagonalization, exact cofactor at seven Euclidean momenta, signed spectral sum, and independent positive quadrature. Numerical checks supplement the interval certificate.'}


def main():
    p = qmatrix_parameters()
    sym = symbolic_certificate()
    hp, lo, hi, cert = certify(p)
    box = uniform_box(p,hp)
    numerical = numerical_crosscheck(p,lo,hi)
    result = {'status':'Scoped positive-integral/radiative-potential certificate; not a strong-angle solution',
              'exact_parameters':{k:str(v) for k,v in p.items()},
              'symbolic':sym,'baseline_certificate':cert,'uniform_classical_box':box,
              'independent_numerical_checks':numerical,
              'limitations':['No full two-loop theta or gauge-complete weak amplitude.',
                             'No assertion that arbitrary physical loop kernels have positive Stieltjes density.',
                             'No quality insertions into propagators or Yukawa vertices.',
                             'No full RG evolution or nonlinear quantum vacuum certificate.',
                             'Interval mpmath elementary arithmetic is not Lean formal verification.']}
    target=HERE/'resolvent_certificate_results.json'
    target.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
