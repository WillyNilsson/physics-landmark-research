#!/usr/bin/env python3
"""Finite-fast-channel continuum volume dynamics, with explicit Dirichlet walls.

Exact symbolic identities and analytic inequalities are distinct from numerical
sine-Galerkin regressions. The Hamiltonian always retains m/(2v). No random
numbers, timing data, or directed-rounding claims occur in the scientific JSON.
"""
from pathlib import Path
from fractions import Fraction
import json
import math
import numpy as np
import scipy.linalg as la
from scipy.optimize import brentq
from scipy.special import roots_legendre
import sympy as sp

CHECKS = []


def check(name, passed, detail=None):
    row = {"name": name, "passed": bool(passed)}
    if detail is not None:
        row["detail"] = detail
    CHECKS.append(row)
    if not passed:
        raise AssertionError(name)


def dilation(nf):
    out = np.zeros((nf, nf))
    for j in range(1, nf):
        n = 2 * j
        out[j - 1, j] = math.sqrt(n * (n - 1)) / 2
        out[j, j - 1] = -out[j - 1, j]
    return out


def symbolic_dilation(nf):
    out = sp.zeros(nf)
    for j in range(1, nf):
        n = 2 * j
        out[j - 1, j] = sp.sqrt(n * (n - 1)) / 2
        out[j, j - 1] = -out[j - 1, j]
    return out


def quadrature(lo, hi, count):
    x, w = roots_legendre(count)
    return (lo + hi) / 2 + (hi - lo) * x / 2, (hi - lo) * w / 2


def basis(v, lo, hi, count):
    k = np.arange(1, count + 1) * math.pi / (hi - lo)
    return (math.sqrt(2 / (hi - lo)) * np.sin((v[:, None] - lo) * k),
            math.sqrt(2 / (hi - lo)) * np.cos((v[:, None] - lo) * k) * k,
            k)


class Galerkin:
    """Sine-Galerkin form matrix; Gauss-Legendre evaluates smooth integrals."""
    def __init__(self, lo, hi, alpha, nv, nf, qcount=None):
        self.lo, self.hi, self.alpha = lo, hi, alpha
        self.nv, self.nf = nv, nf
        self.v, self.w = quadrature(lo, hi, qcount or (4 * nv + 128))
        self.s, self.ds, self.k = basis(self.v, lo, hi, nv)
        self.v1 = self.s.T @ ((self.w / self.v)[:, None] * self.s)
        self.v2 = self.s.T @ ((self.w / self.v**2)[:, None] * self.s)
        deriv = self.s.T @ ((self.w / self.v)[:, None] * self.ds)
        self.deriv_identity_residual = float(la.norm(deriv + deriv.T - self.v2, 2))
        self.skew = (deriv - deriv.T) / 2
        self.d = dilation(nf)
        self.wtop = nf * (2 * nf - 1) / 2
        top = np.zeros((nf, nf))
        top[-1, -1] = self.wtop
        self.g = (np.kron(np.eye(nf), -alpha * np.diag(self.k**2))
                  + alpha * np.kron(self.d, self.skew)
                  + alpha / 4 * np.kron(self.d @ self.d - top, self.v2))
        self.matter = np.kron(np.diag(2 * np.arange(nf) + .5), self.v1)

    def h(self, mass, shift=0):
        return self.g + mass * self.matter + shift * np.eye(self.nv * self.nf)

    def scalar(self, mass, occupation=0):
        metric = -(occupation**2 + occupation + 1) / 8
        return (-self.alpha * np.diag(self.k**2)
                + mass * (occupation + .5) * self.v1
                + self.alpha * metric * self.v2)

    def project(self, scalar_values):
        return self.s.T @ (self.w * scalar_values)

    def evaluate(self, coefficients):
        return self.s @ coefficients.reshape(self.nf, self.nv).T


def diagonal_evolution(h, vector, times):
    e, u = la.eigh(h, check_finite=False)
    coordinates = u.conj().T @ vector
    return [u @ (np.exp(-1j * e * t) * coordinates) for t in times]


def initial_scalar(nv):
    # sqrt(9/10)(s_1-s_3/3) is proportional to sin^3 and normalized.
    out = np.zeros(nv)
    out[0] = 3 / math.sqrt(10)
    out[2] = -1 / math.sqrt(10)
    return out


def scalar_w_max(mass, alpha, lo, hi):
    candidates = [lo, hi]
    if mass > 0 and lo <= alpha / (2 * mass) <= hi:
        candidates.append(alpha / (2 * mass))
    return max(mass / (2 * v) - alpha / (8 * v**2) for v in candidates)


def regularity_bound(gal, mass, scalar, t):
    kinetic = float(np.sum(gal.k**2 * abs(scalar)**2))
    mean_w = float(np.vdot(scalar, (mass / 2 * gal.v1 - gal.alpha / 8 * gal.v2) @ scalar).real)
    maximum = scalar_w_max(mass, gal.alpha, gal.lo, gal.hi)
    kappa2 = kinetic + (maximum - mean_w) / gal.alpha
    energy_bound = gal.alpha * abs(t) * math.sqrt(kappa2) / (math.sqrt(2) * gal.lo)
    derivative_bound = mass / (2 * gal.lo**2) + gal.alpha / (4 * gal.lo**3)
    short_bound = gal.alpha / (math.sqrt(2) * gal.lo) * (
        abs(t) * math.sqrt(kinetic) + t**2 * derivative_bound / 2)
    return {"initial_derivative_norm": math.sqrt(kinetic), "mean_raw_potential": mean_w,
            "maximum_raw_potential": maximum, "kappa_squared": kappa2,
            "energy_state_error_upper": min(2., energy_bound),
            "short_time_state_error_upper": min(2., short_bound),
            "combined_state_error_upper": min(2., energy_bound, short_bound),
            "excited_probability_upper": min(1., energy_bound**2, short_bound**2)}


# Exact oscillator compression and source coefficients.
nf = 3
d = symbolic_dilation(nf)
dlarge = symbolic_dilation(nf + 1)
top = sp.zeros(nf)
top[-1, -1] = sp.Rational(nf * (2 * nf - 1), 2)
check("exact_antihermitian_dilation", d.T == -d)
check("exact_highest_channel_Galerkin_correction", (dlarge**2)[:nf, :nf] == d**2 - top)
check("exact_ground_connection_norm_squared", (d[:, 0].T * d[:, 0])[0] == sp.Rational(1, 2))
check("exact_ground_second_connection_norm_squared", ((d**2)[:, 0].T * (d**2)[:, 0])[0] == sp.Rational(7, 4))
v, alpha, mass = sp.symbols("v alpha m", positive=True)
f = sp.Function("f")(v)
source = alpha * (d[:, 0] * sp.diff(f, v) / v
                  + ((d**2 - top)[:, 0] / 4 - d[:, 0] / 2) * f / v**2)
check("exact_raw_ground_Born_Huang", sp.simplify(source[0] + alpha * f / (8 * v**2)) == 0)
check("exact_two_quanta_source", sp.simplify(source[1] - alpha / sp.sqrt(2) * (-sp.diff(f, v) / v + f / (2 * v**2))) == 0)
check("exact_four_quanta_source", sp.simplify(source[2] - alpha * sp.sqrt(sp.Rational(3, 2)) * f / (4 * v**2)) == 0)
check("Dirichlet_integrated_source_coefficient", -sp.Rational(3, 4) + sp.Rational(1, 8) + sp.Rational(3, 32) == -sp.Rational(17, 32))
check("two_channel_integrated_source_coefficient", -sp.Rational(3, 4) + sp.Rational(1, 8) == -sp.Rational(5, 8))
local_inverse = sp.simplify(source[1] / (2 * mass / v))
check("local_inverse_gap_boundary_trace", sp.simplify(local_inverse - (-alpha * sp.diff(f, v) / (2 * sp.sqrt(2) * mass) + alpha * f / (4 * sp.sqrt(2) * mass * v))) == 0)

# Main continuum packet, retaining the preceding round's interval and alpha.
lo, hi, alph = .4, 1.8, .01
packet_rows = []
convergence_rows = []
cache = {}
for n in (32, 64, 128):
    gal = Galerkin(lo, hi, alph, n, 3)
    check("Galerkin_derivative_integration_identity_" + str(n), gal.deriv_identity_residual < 2e-9)
    check("Galerkin_negative_gravitational_form_" + str(n), la.eigvalsh(gal.g, subset_by_index=[3*n-1, 3*n-1])[0] < 0)
    scalar = initial_scalar(n)
    init = np.zeros(3*n, complex)
    init[:n] = scalar
    full_source = np.column_stack((
        alph / math.sqrt(2) * (-(gal.ds @ scalar) / gal.v + (gal.s @ scalar) / (2 * gal.v**2)),
        alph * math.sqrt(1.5) * (gal.s @ scalar) / (4 * gal.v**2)))
    source_norm2 = float(np.sum(gal.w[:, None] * abs(full_source)**2))
    integrated = alph**2 * (float(np.sum(gal.w * abs(gal.ds @ scalar)**2 / gal.v**2)) / 2
                           - 17 / 32 * float(np.sum(gal.w * abs(gal.s @ scalar)**2 / gal.v**4)))
    check("weighted_source_identity_" + str(n), abs(source_norm2 - integrated) < 1e-13)
    check("source_under_H1_bound_" + str(n), source_norm2 <= alph**2 * np.sum(gal.k**2 * scalar**2) / (2 * lo**2))
    for m in (5, 20, 80, 400):
        h = gal.h(m)
        a = gal.scalar(m)
        check("raw_ground_compression_" + str(n) + "_" + str(m), la.norm(h[:n, :n] - a) < 1e-11)
        evolved = diagonal_evolution(h, init, [.08])[0]
        compressed = diagonal_evolution(a, scalar, [.08])[0]
        lifted = np.zeros_like(evolved)
        lifted[:n] = compressed
        err = float(la.norm(evolved - lifted))
        leak = float(np.vdot(evolved[n:], evolved[n:]).real)
        bounds = regularity_bound(gal, m, scalar, .08)
        check("raw_packet_state_error_bound_" + str(n) + "_" + str(m), err <= bounds["combined_state_error_upper"] + 2e-11)
        check("raw_packet_excitation_bound_" + str(n) + "_" + str(m), leak <= bounds["excited_probability_upper"] + 2e-11)
        check("raw_packet_unitarity_" + str(n) + "_" + str(m), abs(np.vdot(evolved, evolved).real - 1) < 3e-12)
        cache[n, m] = evolved
        packet_rows.append({"geometry_sines": n, "even_fast_channels": 3, "mass": m,
                            "time": .08, "state_error_vs_raw_compression": err,
                            "excited_probability": leak, **bounds})
        if n == 128 and m == 80:
            shifted = diagonal_evolution(gal.h(m, 17), init, [.08])[0]
            shift_residual = float(la.norm(shifted - np.exp(-17j * .08) * evolved))
            check("continuum_Galerkin_constant_shift_identity", shift_residual < 2e-11)
            values, vectors = la.eigh(a)
            cutoff = values[-4]
            subspace = vectors[:, -4:]
            full_u = la.eigh(h)
            up = full_u[1] @ (np.exp(-1j * full_u[0] * .08)[:, None] * (full_u[1][:n, :].T @ subspace))
            ap = subspace * np.exp(-1j * values[-4:] * .08)
            up[:n] -= ap
            measured = float(la.svdvals(up)[0])
            cutoff_bound = .08 / lo * math.sqrt(alph * (scalar_w_max(m, alph, lo, hi) - cutoff) / 2)
            check("uniform_energy_cutoff_subspace_state_bound", measured <= cutoff_bound + 2e-11)
            cutoff_result = {"lower_raw_compressed_energy_cutoff": float(cutoff),
                             "retained_scalar_eigenstates": 4, "operator_state_error": measured,
                             "analytic_operator_state_error_upper": cutoff_bound}

for m in (5, 20, 80, 400):
    differences = []
    for n1, n2 in ((32, 64), (64, 128)):
        embedded = np.zeros((3, n2), complex)
        embedded[:, :n1] = cache[n1, m].reshape(3, n1)
        distance = float(la.norm(embedded.ravel() - cache[n2, m]))
        differences.append(distance)
        convergence_rows.append({"mass": m, "coarse_sines": n1, "fine_sines": n2,
                                 "full_state_difference": distance})
    check("packet_Galerkin_convergence_improves_" + str(m), differences[1] < differences[0])

# Exact block-resonance theorem: numerical roots illustrate, not prove, existence.
resonance_rows = []
resonance_dynamics = []
resonance_delta = Fraction(5, 2) / Fraction(9, 5) - Fraction(1, 2) / Fraction(2, 5)
resonance_Delta = Fraction(5, 2) / Fraction(2, 5) - Fraction(1, 2) / Fraction(9, 5)
check("exact_resonance_monotonicity_gap_5_over_36", resonance_delta == Fraction(5, 36))
roots_by_cutoff = {}
for n in (96, 192):
    gal = Galerkin(lo, hi, alph, n, 2)
    for j in (1, 2, 4, 8, 16, 32):
        def branch_difference(m):
            av = la.eigh(gal.scalar(m, 0), eigvals_only=True, subset_by_index=[n-1, n-1], check_finite=False)[0]
            cv = la.eigh(gal.scalar(m, 2), eigvals_only=True, subset_by_index=[n-j, n-j], check_finite=False)[0]
            return cv - av
        kdiff = ((math.pi / (hi - lo))**2) * (j*j - 1)
        lower = max(0., alph * (kdiff + 7/(8*hi**2) - 1/(8*lo**2)) / float(resonance_Delta))
        upper = alph * (kdiff + 7/(8*lo**2) - 1/(8*hi**2)) / float(resonance_delta)
        root = brentq(branch_difference, 0, upper * (1 + 1e-12), xtol=2e-12)
        check("block_resonance_enclosure_" + str(n) + "_" + str(j), lower - 2e-11 <= root <= upper + 2e-11)
        check("block_resonance_residual_" + str(n) + "_" + str(j), abs(branch_difference(root)) < 3e-10)
        av, au = la.eigh(gal.scalar(root, 0), subset_by_index=[n-1, n-1], check_finite=False)
        cv, cu = la.eigh(gal.scalar(root, 2), subset_by_index=[n-j, n-j], check_finite=False)
        beta = float(cu[:, 0] @ (-alph / math.sqrt(2) * gal.skew) @ au[:, 0])
        roots_by_cutoff[n, j] = root
        resonance_rows.append({"geometry_sines": n, "excited_branch_index_descending": j,
                               "crossing_mass": root, "shared_compressed_energy": float(av[0]),
                               "local_fast_gap_lower": 2 * root / hi,
                               "analytic_mass_lower": lower, "analytic_mass_upper": upper,
                               "cross_block_matrix_element_magnitude": abs(beta),
                               "root_residual": abs(float(cv[0] - av[0]))})
        if n == 192 and j in (4, 16):
            init = np.zeros(2*n, complex)
            init[:n] = au[:, 0]
            times = np.linspace(0, math.pi / max(abs(beta), 1e-8), 121)
            states = diagonal_evolution(gal.h(root), init, times)
            leaks = np.array([np.vdot(x[n:], x[n:]).real for x in states])
            kmax = int(np.argmax(leaks))
            resonance_dynamics.append({"geometry_sines": n, "excited_branch_index_descending": j,
                                       "crossing_mass": root, "sampled_max_excited_probability": float(leaks[kmax]),
                                       "time_at_sampled_maximum": float(times[kmax]),
                                       "sample_count": len(times), "sampled_time_upper": float(times[-1]),
                                       "interpretation": "Finite sine-Galerkin observation; not an asymptotic or all-time transition theorem."})
for j in (1, 2, 4, 8, 16, 32):
    check("resonance_root_geometry_convergence_" + str(j),
          abs(roots_by_cutoff[192, j] - roots_by_cutoff[96, j]) < 1e-6 * (1 + roots_by_cutoff[192, j]))
# The highest tested branch had a visible 96-to-192 shift, so refine that
# branch once more rather than describing the coarse value as converged.
n, j = 384, 32
gal = Galerkin(lo, hi, alph, n, 2)
def refined_branch_difference(m):
    av = la.eigh(gal.scalar(m, 0), eigvals_only=True, subset_by_index=[n-1, n-1], check_finite=False)[0]
    cv = la.eigh(gal.scalar(m, 2), eigvals_only=True, subset_by_index=[n-j, n-j], check_finite=False)[0]
    return cv - av
refined_root = brentq(refined_branch_difference, 0, roots_by_cutoff[192, j] * 1.01, xtol=2e-12)
resonance_refinement = {"branch_index": j, "coarse_sines": 192, "fine_sines": n,
                        "coarse_crossing_mass": roots_by_cutoff[192, j], "fine_crossing_mass": refined_root,
                        "mass_difference": abs(refined_root - roots_by_cutoff[192, j])}
check("highest_resonance_branch_targeted_refinement", resonance_refinement["mass_difference"] < 2e-6)

# Compact-support high-momentum packet. Polynomial bump is H^3 and has zero
# value and first two derivatives at its support endpoints, enough for the proof.
z = sp.symbols("z", real=True)
bump_poly = (1-z*z)**3
bump_integrals = [sp.integrate(sp.diff(bump_poly, z, k)**2, (z, -1, 1)) for k in (0, 1, 2)]
check("exact_compact_packet_normalization_integral", bump_integrals[0] == sp.Rational(2048, 3003))
center, radius, displacement = 2.3, .5, .6
high_lo, high_hi, high_alpha, high_mass = 1., 3., 1., 1.
normalization = 1 / math.sqrt(radius * float(bump_integrals[0]))
def bump(v, derivative=0):
    x = (v-center)/radius
    out = np.zeros_like(x)
    inside = abs(x) < 1
    xx = x[inside]
    if derivative == 0:
        value = (1-xx*xx)**3
    elif derivative == 1:
        value = -6*xx*(1-xx*xx)**2
    else:
        value = -6 + 36*xx*xx - 30*xx**4
    out[inside] = normalization * value / radius**derivative
    return out

theta_min = .5 * math.log((center + radius)/(center + radius - displacement))
theta_max = .5 * math.log((center - radius)/(center - radius - displacement))
check("transport_support_stays_inside_Dirichlet_interval", center-radius-displacement > high_lo and center+radius < high_hi)
check("transport_second_order_positive_lower_condition", theta_max < math.sqrt(2/7))
transport_lower = theta_min / (2*math.sqrt(2))
qv, qw = quadrature(center-radius, center+radius, 384)
dd = dilation(3)
transported = np.array([la.expm(.5*math.log(w/(w-displacement))*dd)[:, 0] for w in qv])
limit_leak = float(np.sum(qw * bump(qv)**2 * np.sum(transported[:, 1:]**2, axis=1)))
check("parallel_transport_lower_bound", limit_leak >= transport_lower**2)
bump_dnorm = math.sqrt(float(bump_integrals[1]/bump_integrals[0])) / radius
bump_ddnorm = math.sqrt(float(bump_integrals[2]/bump_integrals[0])) / radius**2
support_min = center-radius
Fdd_upper = (bump_ddnorm + bump_dnorm / (math.sqrt(2)*support_min)
             + (math.sqrt(7)/8 + 1/(2*math.sqrt(2))) / support_min**2)
potential_upper = high_mass * 4.5 / high_lo + high_alpha * 7.5 / (4*high_lo**2)
high_rows = []
high_cache = {}
for p, n in ((64, 128), (128, 192), (256, 256), (256, 384)):
    gal = Galerkin(high_lo, high_hi, high_alpha, n, 3)
    fvalues = bump(gal.v) * np.exp(1j*p*gal.v)
    coeff = gal.project(fvalues)
    raw_norm = float(la.norm(coeff))
    init = np.zeros(3*n, complex)
    init[:n] = coeff / raw_norm
    t = displacement/(2*high_alpha*p)
    evolved = diagonal_evolution(gal.h(high_mass), init, [t])[0]
    trial_fast = np.array([la.expm(.5*math.log((v+displacement)/v)*dd)[:, 0] for v in gal.v])
    trial_values = (np.exp(1j*p*gal.v + 1j*high_alpha*p*p*t) * bump(gal.v+displacement))[:, None] * trial_fast
    trial_coeff = np.array([gal.project(trial_values[:, j]) for j in range(3)]).ravel()
    trial_difference = float(la.norm(evolved-trial_coeff))
    residual_upper = t * (high_alpha * Fdd_upper + potential_upper)
    leak = float(np.vdot(evolved[n:], evolved[n:]).real)
    check("transport_projection_resolved_" + str(p) + "_" + str(n), abs(raw_norm-1) < 2e-6)
    check("transport_residual_regression_" + str(p) + "_" + str(n), trial_difference <= residual_upper + 3e-6)
    check("transport_excitation_lower_regression_" + str(p) + "_" + str(n), math.sqrt(leak) + 3e-6 >= math.sqrt(limit_leak)-residual_upper)
    high_cache[p, n] = evolved
    high_rows.append({"carrier_momentum": p, "geometry_sines": n, "mass": high_mass, "alpha": high_alpha,
                      "time": t, "initial_projection_norm": raw_norm,
                      "excited_probability": leak, "parallel_transport_limit_probability": limit_leak,
                      "state_error_vs_parallel_transport": trial_difference,
                      "analytic_continuum_residual_upper": residual_upper,
                      "analytic_continuum_excited_norm_lower_using_limit_integral": max(0., math.sqrt(limit_leak)-residual_upper),
                      "analytic_continuum_excited_norm_lower_using_algebraic_bound": max(0., transport_lower-residual_upper)})
check("high_momentum_256_positive_analytic_lower", transport_lower - high_rows[-1]["analytic_continuum_residual_upper"] > 0)
embedded = np.zeros((3, 384), complex)
embedded[:, :256] = high_cache[256, 256].reshape(3, 256)
high_difference = float(la.norm(embedded.ravel() - high_cache[256, 384]))
check("high_momentum_Galerkin_cutoff_stability", high_difference < 2e-5)

out = {
    "status": "passed", "check_count": len(CHECKS), "checks": CHECKS,
    "model": {"volume_interval": [lo, hi], "alpha": alph, "boundary": "Dirichlet on every retained even fast channel",
              "domain": "H^2(I;C^r) intersect H_0^1(I;C^r)",
              "hamiltonian": "alpha(derivative+D_r/(2v))^2 +m(N+1/2)/v-alpha W_r E_top/(4v^2)+B I",
              "ground_energy_subtracted": False, "full_field_limit_claimed": False},
    "exact_algebra": {"source_norm_identity_three_or_more_channels": "alpha^2[1/2 int |f'|^2/v^2-17/32 int |f|^2/v^4]",
                      "source_norm_identity_two_channels": "alpha^2[1/2 int |f'|^2/v^2-5/8 int |f|^2/v^4]",
                      "resonance_delta_exact": str(resonance_delta), "resonance_Delta_exact": str(resonance_Delta),
                      "bump_integrals_exact": [str(x) for x in bump_integrals]},
    "raw_packet_results": packet_rows, "raw_packet_geometry_convergence": convergence_rows,
    "constant_shift_residual": shift_residual, "energy_cutoff_example": cutoff_result,
    "block_resonances": resonance_rows, "highest_resonance_branch_refinement": resonance_refinement,
    "finite_Galerkin_resonance_dynamics": resonance_dynamics,
    "high_momentum": {"interval": [high_lo, high_hi], "input_support": [center-radius, center+radius],
                      "displacement_to_smaller_volume": displacement, "theta_min": theta_min, "theta_max": theta_max,
                      "algebraic_limit_excited_norm_lower": transport_lower, "limit_probability_quadrature": limit_leak,
                      "gauged_packet_second_derivative_norm_upper": Fdd_upper, "bounded_potential_norm_upper": potential_upper,
                      "geometry_cutoff_state_difference_at_p256": high_difference, "rows": high_rows,
                      "mass_limit": "Take p_m=m^2, t_m=s/(2 alpha p_m); residual O(m/p_m) tends to zero while excitation has a fixed positive limit.",
                      "state_restriction": "Carrier H1 norms and negative kinetic energies diverge. This does not refute decoupling for a uniformly regular or energy-limited initial family."},
    "theorems": {"self_adjointness": "Unitary dilation gauge reduces to the Dirichlet Laplacian plus a bounded Hermitian matrix potential.",
                 "state_comparison": "||exp(-itH)P f-P exp(-itA_m)f|| <= alpha |t| kappa_m(f)/(sqrt(2) a), for f in H_0^1.",
                 "kinetic_bound": "kappa_m(f)^2=||f'||^2+(max w_m-<w_m>_f)/alpha for normalized f; w_m=m/(2v)-alpha/(8v^2).",
                 "Galerkin_convergence": "An explicit O(M^-1) finite-time state error follows for H^2 initial states from sine-projection tails; density gives strong convergence for every L^2 initial state.",
                 "unrestricted_no_go": "For every fixed T>0, sup_(0<=t<=T) ||Q exp(-itH_m)P|| has a positive mass-independent lower bound.",
                 "resolvent_obstruction": "When b<5a, infinitely many excited compressed eigenbranches cross the top ground compressed eigenvalue at masses tending to infinity; local fast gaps remain positive and grow."},
    "numerics": "Floating-point quadrature and eigendecompositions are reproducible Galerkin regressions, not directed-rounding certificates. Existence, self-adjointness, resonances, transport obstruction, and continuum error estimates are proved separately in CONTINUUM_THEOREMS.md.",
    "not_claimed": ["A heavy-mass finite-time adiabatic estimate for uniformly regular packets at fixed alpha",
                    "An all-time transition theorem from the observed block resonances", "A zero-volume boundary prescription",
                    "Removal of the fast-channel or field ultraviolet cutoffs", "A physical cosmological state or PC109 solution"]
}
destination = Path(__file__).with_name("continuum_results.json")
destination.write_text(json.dumps(out, indent=2, sort_keys=True, allow_nan=False) + "\n")
print(json.dumps({"status": out["status"], "check_count": len(CHECKS), "output": destination.name,
                  "high_momentum_limit_probability": limit_leak,
                  "largest_cutoff_comparison": max(x["full_state_difference"] for x in convergence_rows if x["fine_sines"] == 128),
                  "high_momentum_cutoff_difference": high_difference}, sort_keys=True))
