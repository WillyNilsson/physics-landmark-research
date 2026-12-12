#!/usr/bin/env python3
"""Audit the finite weighted direct-kernel lemma.

The uniform result is proved in FINITE_WEIGHTED_KERNEL.md. Exact rational
resolvent tests and two independent finite-kernel evaluations are regressions.
The ordinary quadrature in this file is not an interval certificate.
"""
import json
from pathlib import Path
import sys

import mpmath as mp
import sympy as sp

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "round_008/strong_cp_matching"))
from compute_gaugeless_mass_phase import Masters


def exact_algebra():
    q, rho, x, y, s = sp.symbols("q rho x y s", positive=True)
    t, r = q/(1+q), rho/(1+q)
    original = r/((r+t*(1-t))**2*(t*x+(1-t)*y+s*r)**2)
    changed = rho/((rho+q/(1+q))**2*(q*x+y+s*rho)**2)
    assert sp.cancel(original/(1+q)**3-changed) == 0
    X, Y, Q = sp.symbols("X Y Q", positive=True)
    candidate = ((1+Q)/Y**2+(1+1/Q)/X**2)/2
    improved = (1/X+1/Y)**2/2
    assert sp.cancel(candidate-improved-(Q*X-Y)**2/(2*Q*X**2*Y**2)) == 0
    z = sp.symbols("z", positive=True)
    A = sp.diag(4, 9)
    J = sp.diag(1, -1)
    S = sp.diag(1, sp.Rational(1, 3))
    E = sp.Matrix([[sp.Rational(1, 5), sp.Rational(1, 7)],
                   [sp.Rational(1, 7), -sp.Rational(1, 6)]])
    Ao = (E-J*E*J)/2
    Ar = sp.diag(2, 3)
    B = Ar.inv()*E*Ar.inv()
    Bo = Ar.inv()*Ao*Ar.inv()
    R0 = (z*sp.eye(2)+A).inv()
    Rp = (z*sp.eye(2)+A+E).inv()
    Rm = (z*sp.eye(2)+A+J*E*J).inv()
    assert all(sp.cancel(x) == 0 for x in Rp-Rm+2*Rp*Ao*Rm)
    assert (A+E)*S != S*(A+E)
    weighted = S*B*S.inv()
    fro_squared = sum(x*x for x in weighted)
    assert fro_squared < sp.Rational(1, 100)
    r_odd = sp.Rational(1, 126)
    assert S*Bo*S == sp.Matrix([[0, r_odd], [r_odd, 0]])
    T = A*R0
    identities = 0
    for p in range(3):
        for q in range(3):
            left = S*R0*Ar*(B*T)**p*Bo*(T*J*B*J)**q*Ar*R0*S
            right = R0*Ar*(S*B*S.inv()*T)**p*(S*Bo*S)*(
                T*S.inv()*J*B*J*S)**q*Ar*R0
            assert all(sp.cancel(x) == 0 for x in left-right)
            identities += 1
    return {
        "rational_resolvent_identity": True,
        "weighted_middle_factor_identities": identities,
        "deformed_matrix_does_not_commute_with_endpoint_weight": True,
        "weighted_relative_Frobenius_squared": str(fro_squared),
        "eta_certified_upper": "1/10",
        "odd_relative_weighted_norm_exact": str(r_odd),
        "positive_integral_change_of_variables": True,
        "mass_dependent_split_optimum_identity": True,
    }


def direct_kernel(x, y, s):
    master = Masters(mp.mpf(1))
    f = lambda a, b: master._I(a, b, s)
    value = mp.diff(f, (x, y), (1, 1))
    value += mp.diff(f, (x, y), (2, 0))/2
    value += mp.diff(f, (x, y), (0, 2))/2
    assert abs(mp.im(value)) < mp.mpf("1e-40")
    return mp.re(value)


def matrix_kernel(A, x, y):
    vals, U = mp.eigsy(A)
    return U*mp.diag([direct_kernel(x, y, v) for v in vals])*U.T


def positive_finite_offdiag(x, y, scale, precision):
    """Positive t,r representation, with its elementary r integral done first.

    The logarithm formula follows by partial fractions, independently of
    the analytic sunset. A small-z series removes coincident-pole loss.
    """
    with mp.workdps(precision):
        x, y = mp.mpf(x), mp.mpf(y)
        aa, dd, ee = 4+mp.mpf(scale)/5, 9-mp.mpf(scale)/6, mp.mpf(scale)/7
        gap = mp.sqrt((aa-dd)**2+4*ee**2)
        low, high = (aa+dd-gap)/2, (aa+dd+gap)/2
        def integrand(t):
            if t == 0 or t == 1:
                # The improper endpoint is logarithmic and integrable.
                # Its value at the isolated endpoint does not affect the integral.
                return mp.mpf(0)
            a, b = t*(1-t), t*x+(1-t)*y
            dh, dl = b-high*a, b-low*a
            def radial(s):
                z = b/(s*a)-1
                if abs(z) < mp.mpf(".1"):
                    f = mp.fsum((-z)**k/(k+2) for k in range(120))
                else:
                    f = (z-mp.log1p(z))/(z*z)
                return f/(s*a*a)
            if min(abs(dh), abs(dl)) < b/20:
                # This region is away from the integration endpoints.
                value = radial(high)-radial(low)
            else:
                # Cancel the common 1/(a*b) endpoint term analytically.
                value = (high-low)/(dh*dl)
                value -= high*mp.log(b/(high*a))/(dh*dh)
                value += low*mp.log(b/(low*a))/(dl*dl)
            return value/2
        cuts = [0, mp.mpf(".000001"), mp.mpf(".001"), mp.mpf(".1"),
                mp.mpf(".5"), mp.mpf(".9"), mp.mpf(".999"),
                mp.mpf(".999999"), 1]
        return +(ee/gap*mp.quad(integrand, cuts))


def main():
    algebra = exact_algebra()
    runs = []
    for dps in [55, 85]:
        mp.mp.dps = dps
        A = mp.diag([4, 9])
        E = mp.matrix([[mp.mpf(1)/5, mp.mpf(1)/7],
                       [mp.mpf(1)/7, -mp.mpf(1)/6]])
        S = mp.diag([1, mp.mpf(1)/3])
        J = mp.diag([1, -1])
        for texts in [("1", "3"), (".001", "2")]:
            x, y = map(mp.mpf, texts)
            ka = [direct_kernel(x, y, v) for v in [4, 9]]
            first = (ka[0]-ka[1])/(4-9)*E[0, 1]/3
            for scale in [1, 3, 7]:
                K = matrix_kernel(A+scale*E, x, y)
                odd = S*(K-J*K*J)*S/2
                observed = abs(odd[0, 1])
                eta = mp.mpf(scale)/10
                ro = mp.mpf(scale)/126
                constant = (1/mp.sqrt(x)+1/mp.sqrt(y))**2/2
                bound = constant*ro/(1-eta)**2
                remainder = abs(odd[0, 1]-scale*first)
                remainder_bound = constant*ro*((1-eta)**-2-1)
                assert observed < bound
                assert remainder < remainder_bound
                assert remainder > mp.mpf("1e-9")
                row = {
                    "precision": dps,
                    "fermion_squared_masses": texts,
                    "insertion_scale": scale,
                    "finite_weighted_odd_entry": mp.nstr(odd[0, 1], 38),
                    "first_derivative_weighted_entry": mp.nstr(scale*first, 38),
                    "finite_bound": mp.nstr(bound, 38),
                    "remainder": mp.nstr(remainder, 38),
                    "remainder_bound": mp.nstr(remainder_bound, 38),
                }
                if dps == 85:
                    q1 = positive_finite_offdiag(texts[0], texts[1], scale, 45)/3
                    q2 = positive_finite_offdiag(texts[0], texts[1], scale, 65)/3
                    ref = odd[0, 1]
                    error = abs(q2-ref)/abs(ref)
                    assert error < mp.mpf("1e-45"), (texts, scale, error)
                    assert abs(q1-ref)/abs(ref) < mp.mpf("1e-30")
                    row["independent_positive_quadrature"] = {
                        "precisions": [45, 65],
                        "values": [mp.nstr(q1, 38), mp.nstr(q2, 55)],
                        "relative_error_at_65_digits": mp.nstr(error, 10),
                        "role": "Elementary radial integral plus high-precision t quadrature; no directed interval certificate",
                    }
                runs.append(row)
    for lo, hi in zip(runs[:6], runs[6:]):
        assert abs(mp.mpf(lo["finite_weighted_odd_entry"])
                   -mp.mpf(hi["finite_weighted_odd_entry"])) < mp.mpf("1e-35")
    result = {
        "status": "All finite weighted-kernel audits passed",
        "all_checks_passed": True,
        "exact_algebra": algebra,
        "finite_numerical_checks": runs,
        "proved_inequality": "norm(S odd_J(K(A+E)) S) <= r_odd (1/sqrt(x)+1/sqrt(y))^2/[2(1-eta)^2]",
        "scope": "Finite-dimensional scalar direct-matching lemma. Vacuum hypotheses and fermion/Yukawa enclosures must be supplied separately. No full strong-CP solution or novelty certification.",
    }
    data = json.dumps(result, indent=2)+"\n"
    (HERE/"finite_weighted_kernel_results.json").write_text(data)
    print(data, end="")


if __name__ == "__main__":
    main()
