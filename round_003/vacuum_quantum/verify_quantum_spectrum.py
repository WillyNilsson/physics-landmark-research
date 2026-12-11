#!/usr/bin/env python3
"""Reproduce the bounded PC-109 spectrum and winding calculations.

This verifies the identities used in QUANTUM_SPECTRUM.md.  It is an algebra
and high-precision numerical audit, not a proof of a quantum-gravity model.
Only files next to this script are written.  Source PDFs are not needed.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import platform

import mpmath as mp
import sympy as sp


HERE = Path(__file__).resolve().parent
mp.mp.dps = 70
checks: list[str] = []


def identity(name: str, expression: sp.Expr) -> None:
    value = sp.factor(expression)
    assert value == 0, (name, value)
    checks.append(name)


def close(name: str, a: mp.mpf, b: mp.mpf, tol: str = "1e-55") -> None:
    assert abs(a - b) < mp.mpf(tol) * max(1, abs(a), abs(b)), (name, a, b)
    checks.append(name)


L, eta, K, Z, V, X, kappa = sp.symbols("L eta K Z V X kappa", nonzero=True)
q = sp.symbols("q", positive=True)
F = -V * eta * X + K * (eta * X - 1) ** 2 / 2 - Z * X**2 / 2
FX, FXX = sp.diff(F, X), sp.diff(F, X, 2)
T = -L * FX.subs(X, 1 / L)
N = -FXX
identity("off_shell_tangential_coefficient", T - (Z - K * eta**2 + eta * L * (K + V)))
identity("off_shell_normal_coefficient", N - (Z - K * eta**2))
background = {eta: q * L, V: K * (q - 1)}
identity("background_FX", FX.subs(X, 1 / L).subs(background) + Z / L)
identity("background_T", T.subs(background) - Z)

b = Z / L**2
rho_f = -V - V**2 / (2 * K) - 3 * Z / (2 * L**2)
identity("background_total_density", (F.subs(X, 1 / L) - rho_f).subs(background) - b)

# First-order stress computed directly from T_ab=(F-rho)g_ab-FX/X Y_aY_b.
# In unitary gauge delta X=-s/(2L), delta g_55=s, delta(g^55)=-s.
s = sp.symbols("s")
FX0 = FX.subs(X, 1 / L).subs(background)
FXX0 = FXX.subs(background)
dX = -s / (2 * L)
dF = FX0 * dX
dT55 = b * s + dF - (FXX0 * L - FX0 * L**2) * dX / L**2
# Four tangential components give 4*dF after the inverse-metric variation;
# the background T55=2b contributes -2b*s to the full trace variation.
dTrace = 4 * dF + dT55 - 2 * b * s
identity("delta_F", dF - b * s / 2)
identity("delta_T55", dT55 - (3 * b / 2 + K * q**2 / 2) * s)
identity("delta_full_trace", dTrace - dT55)
identity("normal_trace_reversed_source", dT55 - (6 * b * s + dTrace) / 3 - (K * q**2 / 3 - b) * s)
identity("tangential_trace_reversed_scalar_source", dF - dTrace / 3 + K * q**2 * s / 6)

# Independent Einstein-frame zero-mode Hessian, before imposing eta=qL.
ellvar, Lref, etafix = sp.symbols("ellvar Lref etafix", positive=True)
U = rho_f * ellvar + V * etafix - K * (etafix - ellvar) ** 2 / (2 * ellvar) + Z / (2 * ellvar)
UE = (Lref / ellvar) ** 2 * U
mass_hessian = (2 * kappa * L / 3) * sp.diff(UE, ellvar, 2).subs({ellvar: L, Lref: L, etafix: eta}).subs(background)
ms_expr = -2 * kappa * K * q**2 / 3
ma_expr = 2 * kappa * Z / L**2
identity("zero_mode_radius_hessian", mass_hessian - ms_expr - ma_expr)

# Covariant scalar reconstruction. p represents the scalar d'Alembertian.
# The curvature commutator is D^nu D_nu D_mu s=D_mu Box s+lambda D_mu s.
k2, ma2, ms2, p = sp.symbols("k2 ma2 ms2 p", nonnegative=True)
lam = -ma2 / 2
cy2 = 1 + 3 * ms2 / ma2
mr2 = ms2 + ma2
D = k2 + ma2 / 3
A = -ma2 / (6 * D)
B = 1 / D
M2 = mr2 + cy2 * k2
identity("mixed_constraint", -3 * A + lam * B)
identity("tangential_hessian_constraint", -A + k2 * B / 2 - sp.Rational(1, 2))
identity("current_constraint_on_pole", 4 * A + B * M2 - cy2)
Ehat_mu_g = A * (k2 - p) / 2 - lam * A - ms2 / 4
Ehat_55 = (k2 * B - 1) * p / 2 + 2 * k2 * A + mr2 / 2
identity("tangential_residual_factorization", Ehat_mu_g + A * (p - M2) / 2)
identity("normal_residual_factorization", Ehat_55 - A * (p - M2))
trace_Ehat = 4 * Ehat_mu_g + Ehat_55
identity("ordinary_tangential_Einstein_residual", Ehat_mu_g - trace_Ehat / 2)
identity("ordinary_normal_Einstein_residual", Ehat_55 - trace_Ehat / 2 - 3 * A * (p - M2) / 2)
Zs = -3 * L * A / (4 * kappa)
identity("positive_scalar_residue", Zs - L * ma2 / (8 * kappa * (k2 + ma2 / 3)))
identity("radion_residue_limit", Zs.subs(k2, 0) - 3 * L / (8 * kappa))
identity("winding_mass_ratio", mr2 / cy2 - ma2 * (ms2 + ma2) / (3 * ms2 + ma2))
identity("winding_mass_lower_gap", mr2 / cy2 - ma2 / 3 - 2 * ma2**2 / (3 * (3 * ms2 + ma2)))
identity("winding_mass_upper_gap", ma2 - mr2 / cy2 - 2 * ma2 * ms2 / (3 * ms2 + ma2))
identity("real_flux_mass_form", rho_f.subs(background) - 3 * (ms_expr * (1 - 1 / q**2) - ma_expr) / (4 * kappa))

# Curved zero-mode determinant matching: vector Ricci operator + Proca mass.
ell = sp.symbols("ell", positive=True)
identity("Proca_graviton_ghost_match", -3 / ell**2 + 6 / ell**2 - 3 / ell**2)

# Leading off-shell determinant and curvature source are a separate calculation.
C = sp.symbols("C", positive=True)
Woff = -C * (N / T) ** 2 / L**4
a = -K * q**2 / Z
Wpath = -C * (L**-4 + 2 * a * L**-2 + a**2)
identity("off_shell_value_on_classical_eta", Woff.subs(background) - Wpath)
source = sp.diff(Woff, L) + q * sp.diff(Woff, eta) - Woff / L
identity("global_derivative_of_leading_scalar_term", source.subs(background) - C * (5 / L**5 + 6 * a / L**3 + a**2 / L))

def cfun(z: mp.mpf) -> mp.mpf:
    if z == 0:
        return mp.zeta(5)
    e = mp.exp(-z)
    return mp.polylog(5, e) + z * mp.polylog(4, e) + z**2 * mp.polylog(3, e) / 3


def flat_winding_scaled(z: mp.mpf) -> mp.mpf:
    """W times (L/c)^4 for a real scalar."""
    return -3 * cfun(z) / (4 * mp.pi**2)


def h4_winding_scaled(spin: int, r: mp.mpf, z: mp.mpf) -> mp.mpf:
    """W times L_eff^4; r=L_eff/ell, z=m L_eff.

    spin=2 uses operator -D^2-2/ell^2+m^2; spin=0 uses
    -D^2+m^2.  Their spectral gaps both include 9/(4 ell^2).
    """
    r, z = mp.mpf(r), mp.mpf(z)
    def integrand(t: mp.mpf) -> mp.mpf:
        if t == 0:
            return mp.mpf("0")
        th = mp.tanh(mp.pi * t / r) if r else mp.mpf(1)
        freq = mp.sqrt(t * t + mp.mpf(9) * r * r / 4 + z * z)
        return t * (t * t + (spin + mp.mpf("0.5"))**2 * r * r) * th * mp.log(-mp.expm1(-freq))
    integral = mp.quad(integrand, [0, min(mp.mpf(1), r) if r else mp.mpf("0.1"), 1, 5, 20, mp.inf])
    return (2 * spin + 1) * integral / (8 * mp.pi**2)


# Independent Bose-log integral checks the winding-polylog formula.
flat_checks = {}
for zval in ["0", "0.1", "1", "5"]:
    znum = mp.mpf(zval)
    integral = h4_winding_scaled(0, mp.mpf(0), znum)
    formula = flat_winding_scaled(znum)
    close("Bose_integral_vs_winding_series_z=" + zval, integral, formula)
    flat_checks[zval] = mp.nstr(formula, 35)

# Independent small-curvature and small-mass asymptotics.  The tolerances
# accommodate the omitted O(r^4 log r) / O(z^4 log z) terms, not roundoff.
eps = mp.mpf("1e-3")
Czero = 3 * mp.zeta(5) / (4 * mp.pi**2)
scalar_curved = h4_winding_scaled(0, eps, mp.mpf(0))
tensor_curved = h4_winding_scaled(2, eps, mp.mpf(0))
close("H4_scalar_first_curvature_coefficient", scalar_curved,
      -Czero + eps**2 * mp.zeta(3) / (4 * mp.pi**2), "1e-10")
close("H4_tensor_first_curvature_coefficient", tensor_curved,
      -5 * Czero - 5 * eps**2 * mp.zeta(3) / (2 * mp.pi**2), "1e-10")
close("flat_scalar_first_mass_coefficient", flat_winding_scaled(eps),
      -Czero + eps**2 * mp.zeta(3) / (8 * mp.pi**2), "1e-10")

def uv_fraction(r: mp.mpf) -> tuple[mp.mpf, mp.mpf]:
    """Specified proper-time diagnostic, not a universal UV-completion bound.

    Fraction of the formal massless flat winding integral contributed by
    proper times 0<s<Lambda^-2, r=Lambda*L/c.  The returned tail bound follows
    monotonicity of Q(5/2,x) and sum_{n>N}n^-5 <= 1/(4*N^4).
    """
    r = mp.mpf(r)
    nmax = max(100, int(mp.ceil(40 / r)))
    def Q(n: int) -> mp.mpf:
        return mp.gammainc(mp.mpf("2.5"), (n * r)**2 / 4, mp.inf, regularized=True)
    value = mp.fsum(Q(n) / mp.mpf(n)**5 for n in range(1, nmax + 1)) / mp.zeta(5)
    tail = Q(nmax + 1) / (4 * mp.mpf(nmax)**4 * mp.zeta(5))
    return value, tail


uv_checks = {}
for rval in ["0.1", "1", "2", "5", "10", "20"]:
    val, tail = uv_fraction(mp.mpf(rval))
    assert 0 < val < 1 and tail < mp.mpf("1e-80")
    uv_checks[rval] = {"fraction": mp.nstr(val, 40), "truncation_bound": mp.nstr(tail, 8)}
checks.append("proper_time_UV_fractions_in_unit_interval_with_tail_bounds")

# An admissible weak-coupling AdS example, not a positive vacuum or PC-109 solution.
kn = mp.mpf("1e-30")
Ln, qn = mp.mpf(1), mp.mpf(2)
man2, msn2 = mp.mpf("0.01"), mp.mpf("0.02")
Kn = -3 * msn2 / (2 * kn * qn**2)
Vn = Kn * (qn - 1)
Zn = man2 * Ln**2 / (2 * kn)
rhon = -Vn - Vn**2 / (2 * Kn) - 3 * Zn / (2 * Ln**2)
cyn = mp.sqrt(1 + 3 * msn2 / man2)
elln = mp.sqrt(6 / man2)
mrn = mp.sqrt(msn2 + man2)
zarg = mrn * Ln / cyn
Wscalar = h4_winding_scaled(0, Ln / (cyn * elln), zarg) * (cyn / Ln)**4
Wtensor = h4_winding_scaled(2, Ln / elln, mp.mpf(0)) / Ln**4
Wflat = -3 * mp.zeta(5) * (5 + cyn**4) / (4 * mp.pi**2 * Ln**4)
assert rhon > 0 and Kn < 0 and Zn > 0 and Wscalar < 0 and Wtensor < 0
checks.append("controlled_example_domain_and_negative_curved_winding")
controlled = {
    "kappa5_squared": kn, "L": Ln, "q": qn, "K": Kn, "V": Vn, "Z": Zn,
    "rho_f": rhon, "mA_squared": man2, "ms0_squared": msn2,
    "cy": cyn, "mrad": mrn, "ell_AdS": elln, "R4": -2 * man2,
    "M5": kn**(-mp.mpf(1)/3), "suggested_cutoff": mp.mpf(100),
    "Lambda_L_over_cy": 100 * Ln / cyn, "winding_energy_scale": cyn / Ln,
    "scalar_derivative_expansion_parameter_at_cutoff": Ln * mp.mpf(100)**mp.mpf("2.5") / mp.sqrt(Zn),
    "gravitational_expansion_parameter_at_cutoff": mp.sqrt(kn) * mp.mpf(100)**mp.mpf("1.5"),
    "sqrt_X_vertex_prefactor": -(Ln * qn) * (Kn + Vn) * Ln / Zn,
    "mass_winding_argument": zarg, "W_scalar_exact_H4": Wscalar,
    "W_tensor_exact_H4": Wtensor, "W_total_exact_H4": Wscalar + Wtensor,
    "W_massless_flat_leading": Wflat,
    "relative_difference_curved_from_flat": (Wscalar + Wtensor) / Wflat - 1,
    "absolute_loop_over_classical_U": abs(Wscalar + Wtensor) / (Zn / Ln),
}

# Old round-002 dimensionless example: the inferred speed is a lower bound
# from Z < L W_C.  Evaluating at equality is conservative, not a dS point.
Lold = mp.mpf("109.6966092950723560453960483")
Wold = mp.mpf("7.65335774780714485e-56")
Zmax = Lold * Wold
cy2min = 1 + mp.mpf("4.5") * Lold**2 / Zmax
cymin = mp.sqrt(cy2min)
Cold = 3 * mp.zeta(5) / (4 * mp.pi**2)
old = {
    "scope": "Conservative boundary estimate in the earlier dimensionless normalization, not a physical observed-scale fit.",
    "L": Lold, "W_C": Wold, "K": mp.mpf(-2), "V": mp.mpf(-1), "q": mp.mpf("1.5"),
    "kappa5_squared": mp.mpf(1), "M5": mp.mpf(1), "Z_strict_upper_bound": Zmax,
    "cy_strict_lower_bound": cymin, "cy_over_L_strict_lower_bound": cymin / Lold,
    "M5_L_over_cy_strict_upper_bound": Lold / cymin,
    "formal_massless_scalar_W_abs_lower_bound": Cold * cymin**4 / Lold**4,
    "formal_W_abs_over_old_W_lower_bound": Cold * cymin**4 / (Lold**4 * Wold),
    "interpretation": "The formal determinant probes energies above M5; its magnitude is not a controlled physical prediction.",
}


def serial(value):
    if isinstance(value, dict):
        return {key: serial(val) for key, val in value.items()}
    if isinstance(value, (list, tuple)):
        return [serial(val) for val in value]
    if isinstance(value, mp.mpf):
        return mp.nstr(value, 45)
    return value


result = {
    "status": "bounded quadratic spectrum / on-shell winding audit; not a solution of PC-109",
    "versions": {"python": platform.python_version(), "sympy": sp.__version__, "mpmath": mp.__version__},
    "precision_decimal_digits": mp.mp.dps,
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "checks_passed": checks, "check_count": len(checks),
    "flat_winding_integral_checks": flat_checks,
    "proper_time_UV_diagnostic": uv_checks,
    "controlled_AdS_example": controlled,
    "old_candidate_cutoff_diagnostic": old,
}
(HERE / "quantum_spectrum_results.json").write_text(json.dumps(serial(result), indent=2) + "\n")
print(f"PASS: {len(checks)} symbolic/numerical checks")
print("Exact H4 winding, controlled AdS example:", mp.nstr(Wscalar + Wtensor, 30))
print("Earlier candidate cy/L lower bound:", mp.nstr(cymin / Lold, 20))
print("Wrote quantum_spectrum_results.json")
