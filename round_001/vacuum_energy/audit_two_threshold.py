#!/usr/bin/env python3
"""Independent interval audit of the conditional two-threshold potential.

This does not import the author's checker or use polylogarithms, numerical
differentiation, or the author's root finder.  The first winding and its
analytic derivatives are evaluated with mpmath.iv; explicit analytic bounds
enclose every omitted winding.  The result is a numerical interval existence
certificate conditional on the specified potential and the interval library's
correct implementation.  It is not a formal proof-assistant certificate or a
physical solution to the cosmological-constant problem.

Run: python audit_two_threshold.py
Output: audit_interval_results.json beside this script.
"""

from __future__ import annotations

import json
from pathlib import Path

import mpmath
from mpmath import iv, mp


iv.dps = 60
mp.dps = 90
A_TEXT = "1e-40"
R_TEXT = "1.00649800458406713214808965898563177187581488"
LEFT_TEXT = "109.69660"
RIGHT_TEXT = "109.69662"

# These decimal strings define the audited mathematical inputs exactly.
a = iv.mpf(A_TEXT)
r = iv.mpf(R_TEXT)
bracket = iv.mpf([LEFT_TEXT, RIGHT_TEXT])
left = iv.mpf(LEFT_TEXT)
right = iv.mpf(RIGHT_TEXT)

# For y >= 109, all n >= 2 windings and their first two derivatives obey
# the following geometric bounds, where q = exp(-y):
#
# |tail C|   <= (1+y+y^2/3) q^2 / (8(1-q))
# |tail C'|  <= (y+y^2)     q^2 / (12(1-q))
# |tail C''| <= (y^2+y+1)   q^2 / (6(1-q)).
#
# Proof: write P(u) = exp(-u)(1+u+u^2/3).  The derivatives of
# P(n y)/n^5 are exp(-n y) times
#    (1+n y+n^2 y^2/3)/n^5,
#    -(n y+n^2 y^2)/(3 n^4),
#    (n^2 y^2-n y-1)/(3 n^3).
# For n >= 2, replace the remaining reciprocal powers by respectively
# 1/8, 1/4, 1/2 after bounding each polynomial with n^2 times its
# positive coefficient sum.  Sum exp(-n y) from n=2 onward exactly.

domain = iv.mpf(["109", "111"])
q = iv.exp(-domain)
geometric = q**2 / (1 - q)
tail_bounds = [
    (1 + domain + domain**2 / 3) * geometric / 8,
    (domain + domain**2) * geometric / 12,
    (domain**2 + domain + 1) * geometric / 6,
]
tail_budget = iv.mpf("1e-80")
assert all(bound < tail_budget for bound in tail_bounds)
assert bracket >= 109 and bracket <= 111
assert r * bracket >= 109 and r * bracket <= 111
tail_error = iv.mpf(["-1e-80", "1e-80"])


def winding_with_tail(y, order):
    """Interval enclosure of C^(order)(y, 0), order=0, 1, 2."""
    if order == 0:
        value = iv.exp(-y) * (1 + y + y**2 / 3)
    elif order == 1:
        value = -iv.exp(-y) * (y + y**2) / 3
    elif order == 2:
        value = iv.exp(-y) * (y**2 - y - 1) / 3
    else:
        raise ValueError("Only the first two derivatives are supported")
    return value + tail_error


def combined(y, order=0):
    return (
        2 * r**order * winding_with_tail(r * y, order)
        - winding_with_tail(y, order)
    )


def potential(y):
    return a / y**9 + combined(y) / y**6


def first_derivative(y):
    return -9 * a / y**10 + combined(y, 1) / y**6 - 6 * combined(y) / y**7


def second_derivative(y):
    return (
        90 * a / y**11
        + combined(y, 2) / y**6
        - 12 * combined(y, 1) / y**7
        + 42 * combined(y) / y**8
    )


prime_left = first_derivative(left)
prime_right = first_derivative(right)
energy_enclosure = potential(bracket)
curvature_enclosure = second_derivative(bracket)
assert prime_left < 0
assert prime_right > 0
assert energy_enclosure > 0
assert curvature_enclosure > 0

# Separate point estimate, using eight explicit windings and analytic
# derivatives.  This estimate is not what proves existence or positivity.
aa, rr = mp.mpf(A_TEXT), mp.mpf(R_TEXT)


def direct(y, order=0):
    answer = mp.mpf(0)
    for n in range(1, 9):
        u = n * y
        if order == 0:
            polynomial = 1 + u + u**2 / 3
        elif order == 1:
            polynomial = -(u + u**2) / 3
        else:
            polynomial = (u**2 - u - 1) / 3
        answer += mp.exp(-u) * polynomial / n ** (5 - order)
    return answer


def direct_combined(y, order=0):
    return 2 * rr**order * direct(rr * y, order) - direct(y, order)


def point_v(y):
    return aa / y**9 + direct_combined(y) / y**6


def point_vp(y):
    return -9 * aa / y**10 + direct_combined(y, 1) / y**6 - 6 * direct_combined(y) / y**7


def point_vpp(y):
    return (
        90 * aa / y**11 + direct_combined(y, 2) / y**6
        - 12 * direct_combined(y, 1) / y**7
        + 42 * direct_combined(y) / y**8
    )


# Scale the very small derivative before root finding.
root = mp.findroot(
    lambda y: point_vp(y) * y**10 / aa,
    (mp.mpf("109.6"), mp.mpf("109.8")),
    solver="anderson",
)
assert mp.mpf(LEFT_TEXT) < root < mp.mpf(RIGHT_TEXT)
farther_value = point_v(root + 100)
assert 0 < farther_value < point_v(root)

result = {
    "status": "Independent numerical interval certificate, conditional on the specified potential and trusted mpmath.iv implementation",
    "scope": "Unique positive local minimum in the displayed bracket; not a global minimum, physical model, or formal proof-assistant certificate",
    "potential": "v(x) = a/x^9 + [2 C(r*x,0) - C(x,0)]/x^6",
    "parameters_exact_decimals": {"a": A_TEXT, "r": R_TEXT},
    "mpmath_version": mpmath.__version__,
    "interval_decimal_precision": iv.dps,
    "point_decimal_precision": mp.dps,
    "bracket": [LEFT_TEXT, RIGHT_TEXT],
    "tail_domain": ["109", "111"],
    "tail_bounds": {f"C_derivative_order_{k}": str(v) for k, v in enumerate(tail_bounds)},
    "symmetric_tail_budget_per_derivative": str(tail_error),
    "first_derivative_left": str(prime_left),
    "first_derivative_right": str(prime_right),
    "potential_over_whole_bracket": str(energy_enclosure),
    "second_derivative_over_whole_bracket": str(curvature_enclosure),
    "point_estimate_from_eight_windings": {
        "x": mp.nstr(root, 70),
        "v": mp.nstr(point_v(root), 70),
        "v_second": mp.nstr(point_vpp(root), 70),
        "scaled_stationarity_residual": mp.nstr(point_vp(root) * root**10 / aa, 12),
        "v_at_x_plus_100": mp.nstr(farther_value, 45),
    },
    "logic": "Continuity and opposite endpoint derivative signs give a stationary point. Strictly positive v'' on the whole bracket makes it unique there and a strict local minimum. Strictly positive v on the whole bracket proves positive energy. Analytic winding tail bounds justify replacing all later windings by the displayed symmetric enclosure.",
}
output = Path(__file__).with_name("audit_interval_results.json")
output.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
