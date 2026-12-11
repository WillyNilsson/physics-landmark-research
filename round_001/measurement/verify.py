"""Reproduce the PC-308 exploratory calculations; this is not a problem checker.

Run: python verify.py
Only NumPy and SymPy are needed.  Analytic proofs are in REPORT.md.
"""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parent
I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Z = np.diag([1, -1]).astype(complex)


def comm(a, b):
    return a @ b - b @ a


def embed(a, site, n):
    out = np.array([[1]], dtype=complex)
    for j in range(n):
        out = np.kron(out, a if j == site else I2)
    return out


def dissipator(a, covariance, zz):
    out = np.zeros_like(a, dtype=complex)
    for i, zi in enumerate(zz):
        for j, zj in enumerate(zz):
            out -= 0.5 * covariance[i, j] * comm(zi, comm(zj, a))
    return out


def cycle(n):
    a = np.zeros((n, n))
    for j in range(n):
        a[j, (j + 1) % n] = a[(j + 1) % n, j] = 1
    return a


def covariance_frontier():
    # Exact primal and dual certificates, with no numerical SDP solver.
    a = sp.Matrix(cycle(5)).applyfunc(sp.Integer)
    one = sp.ones(5)
    abar = one - sp.eye(5) - a
    cov = sp.eye(5) / 5 + (sp.sqrt(5) - 1) * a / 10
    dual = sp.sqrt(5) * sp.eye(5) + (5 - sp.sqrt(5)) * abar / 2 - one
    assert sp.trace(cov) == 1
    assert sp.simplify(sum(cov) - sp.sqrt(5)) == 0
    assert (cov * dual).applyfunc(sp.simplify) == sp.zeros(5)
    # Avoid generic cubic root expressions from a symbolic eigensolver.
    # A real symmetric matrix whose annihilating polynomial has only
    # nonnegative roots is positive semidefinite.
    ca, cb = sp.sqrt(5)/5, (5-sp.sqrt(5))/10
    db = 5*(sp.sqrt(5)-1)/2
    assert (cov*(cov-ca*sp.eye(5))*(cov-cb*sp.eye(5))).applyfunc(sp.simplify) == sp.zeros(5)
    assert (dual*(dual-db*sp.eye(5))).applyfunc(sp.simplify) == sp.zeros(5)
    assert ca > 0 and cb > 0 and db > 0
    t = sp.Symbol('t')
    assert sp.simplify(cov.charpoly(t).as_expr()-t**2*(t-ca)*(t-cb)**2) == 0
    assert sp.simplify(dual.charpoly(t).as_expr()-t**3*(t-db)**2) == 0
    eig_c = {"0":2,str(ca):1,str(cb):2}
    eig_d = {"0":3,str(db):2}

    n, h, coupling = 5, 0.7, 1.3
    xx, zz = [embed(X, j, n) for j in range(n)], [embed(Z, j, n) for j in range(n)]
    ham = -coupling * sum(zz[j] @ zz[(j + 1) % n] for j in range(n)) - h * sum(xx)
    coherence = np.zeros((2**n, 2**n), dtype=complex)
    coherence[0, -1] = 1
    cases = {
        "independent": np.eye(n) / n,
        "two_site_channel": np.outer([1, 1, 0, 0, 0], [1, 1, 0, 0, 0]) / 2,
        "cycle5_covariance": np.array(cov, dtype=float),
        "global": np.ones((n, n)) / n,
    }
    numerical = []
    for name, c in cases.items():
        drift = dissipator(ham, c, zz)
        formula = 2 * h * sum(c[j, j] * xx[j] for j in range(n))
        gamma = 2 * c.sum()
        energy_norm = np.linalg.norm(drift, 2)
        r_drift = float(np.linalg.norm(drift - formula))
        r_dephase = float(np.linalg.norm(dissipator(coherence, c, zz) + gamma * coherence))
        assert r_drift < 1e-12 and r_dephase < 1e-12
        assert abs(energy_norm - 2 * h * np.trace(c)) < 1e-12
        numerical.append({"case": name, "gamma_dissipative": float(gamma),
                          "energy_drift_operator_norm": float(energy_norm),
                          "h_gamma_over_energy_drift": float(h * gamma / energy_norm),
                          "drift_formula_residual": r_drift,
                          "coherence_formula_residual": r_dephase})
    rng = np.random.default_rng(20261212)
    nonuniform = []
    for trial in range(5):
        fields = rng.uniform(0.2, 1.8, n) * rng.choice([-1,1], n)
        # Allow arbitrary diagonal interactions, including a five-body term.
        diagonal = np.diag(rng.normal(size=2**n))
        hamiltonian = diagonal - sum(fields[j]*xx[j] for j in range(n))
        w = np.abs(fields)
        transform = np.diag(1/np.sqrt(w))
        c = transform @ np.array(cov,dtype=float) @ transform
        drift = dissipator(hamiltonian,c,zz)
        gamma = 2*c.sum()
        e_norm = np.linalg.norm(drift,2)
        expected_drift = 2*sum(fields[j]*c[j,j]*xx[j] for j in range(n))
        residual = float(np.linalg.norm(drift-expected_drift))
        assert residual < 1e-11
        assert abs(e_norm - 2*np.dot(w,np.diag(c))) < 1e-11
        b = 1/np.sqrt(w)
        transformed_ratio = float(b @ np.array(cov,dtype=float) @ b)
        assert abs(gamma/e_norm-transformed_ratio) < 1e-11
        nonuniform.append({"trial":trial,"transverse_fields":fields.tolist(),
                           "formula_residual":residual,
                           "gamma_over_energy_drift":float(gamma/e_norm),
                           "weighted_theta_primal_objective":transformed_ratio,
                           "claim":"A feasible weighted point; optimality is not asserted."})
    return {"cycle5_optimum_exact": "sqrt(5)", "covariance_eigenvalues": eig_c,
            "dual_eigenvalues": eig_d, "primal_dual_product": "exact zero",
            "numerical_cases": numerical,"nonuniform_hamiltonian_stress_checks":nonuniform}


def reservoir_operators(m, symbolic=False):
    # Use the system energy basis: H_S=diag(+1/2,-1/2),
    # target pointer observable is [[0,1],[1,0]] in this basis.
    if symbolic:
        eye = sp.eye(m + 1)
        up = sp.zeros(m + 1)
        for n in range(m):
            up[n + 1, n] = 1
        lower = sp.Matrix([[0, 0], [1, 0]])
        k = sp.kronecker_product(lower, up) + sp.kronecker_product(lower.T, up.T)
        ham = sp.kronecker_product(sp.diag(sp.Rational(1, 2), sp.Rational(-1, 2)), eye)
        ham += sp.kronecker_product(sp.eye(2), sp.diag(*range(m + 1)))
        pp, pm, p0 = (k*k+k)/2, (k*k-k)/2, sp.eye(2*(m+1))-k*k
    else:
        eye = np.eye(m + 1)
        up = np.diag(np.ones(m), -1)
        lower = np.array([[0., 0.], [1., 0.]])
        k = np.kron(lower, up) + np.kron(lower.T, up.T)
        ham = np.kron(np.diag([0.5, -0.5]), eye) + np.kron(np.eye(2), np.diag(np.arange(m+1)))
        pp, pm, p0 = (k@k+k)/2, (k@k-k)/2, np.eye(2*(m+1))-k@k
    return ham, k, (pp, pm, p0)


def effect_uniform(p, m):
    return sp.Matrix(2, 2, lambda a, b:
                     sum(p[a*(m+1)+n, b*(m+1)+q] for n in range(m+1) for q in range(m+1))/(m+1))


def finite_reservoir():
    exact = []
    pointer = sp.Matrix([[0, 1], [1, 0]])
    for m in [1, 2, 3, 5]:
        ham, k, projectors = reservoir_operators(m, True)
        pp, pm, p0 = projectors
        assert ham*k-k*ham == sp.zeros(2*(m+1))
        assert pp+pm+p0 == sp.eye(2*(m+1))
        for p in projectors:
            assert p*p == p and p.T == p
        assert pp*pm == sp.zeros(2*(m+1))
        r = sp.Rational(m, m+1)
        assert effect_uniform(pp, m) == r*(sp.eye(2)+pointer)/2
        assert effect_uniform(pm, m) == r*(sp.eye(2)-pointer)/2
        assert effect_uniform(p0, m) == sp.eye(2)/(m+1)
        # Instrument state for a conclusive + outcome, with a + pointer input.
        input_density = sp.kronecker_product((sp.eye(2)+pointer)/2, sp.ones(m+1)/(m+1))
        joint = pp*input_density*pp/r
        reduced = sp.Matrix(2, 2, lambda a,b: sum(joint[a*(m+1)+n,b*(m+1)+n] for n in range(m+1)))
        expected = (sp.eye(2) + sp.Rational(m-1,m)*pointer)/2
        assert reduced == expected
        exact.append({"M":m,"commutator":"exact zero","abort_probability":str(1-r),
                      "conditional_plus_fidelity":str(1-sp.Rational(1,2*m)),
                      "uniform_effects":"E+- = M/(M+1) * (I +- X_energy_basis)/2; E0=I/(M+1). X_energy_basis is the desired physical pointer axis, denoted Z_S in REPORT.md."})

    rng = np.random.default_rng(20261211)
    numerical = []
    for m in [1, 2, 3, 7, 15, 31]:
        ham,k,(pp,pm,p0) = reservoir_operators(m)
        # Sine amplitudes maximize sum c[n]*c[n+1] at fixed norm.
        c = np.sqrt(2/(m+2))*np.sin((np.arange(m+1)+1)*np.pi/(m+2))
        visibility = float(c[:-1]@c[1:])
        assert abs(visibility - np.cos(np.pi/(m+2))) < 1e-12
        # Symmetrically assign the unresolved edge outcome to + or -.
        vp = pp + p0/2
        effect = np.zeros((2,2))
        for a in range(2):
            for b in range(2):
                effect[a,b] = c@vp[a*(m+1):(a+1)*(m+1), b*(m+1):(b+1)*(m+1)]@c
        expected = (np.eye(2)+visibility*X.real)/2
        error = float(np.linalg.norm(effect-expected))
        max_energy_change = 0.
        for _ in range(12):
            psi = rng.normal(size=2*(m+1)) + 1j*rng.normal(size=2*(m+1))
            psi /= np.linalg.norm(psi)
            rho = np.outer(psi,psi.conj())
            out = pp@rho@pp + pm@rho@pm + p0@rho@p0
            max_energy_change=max(max_energy_change,abs(np.trace(ham@(out-rho))))
        assert error < 1e-12 and max_energy_change < 1e-12
        numerical.append({"M":m,"sine_visibility":visibility,
                          "eigenstate_error_probability":(1-visibility)/2,
                          "effect_formula_residual":error,
                          "max_ensemble_energy_change":float(max_energy_change)})
    return {"exact_uniform_checks":exact,"sine_battery_checks":numerical,
            "scope":"Conservation is [H_total,K]=0 and ensemble conservation of every energy moment, not a proof of trajectory-wise expectation conservation or of physical collapse."}


def unraveling_witness():
    # Exact density-matrix agreement does not imply trajectory agreement.
    # Both processes have rho01(t)=rho01(0)*exp(-2 gamma t).
    # Unitary random phases keep the branch weight fixed. Collapse diffusion
    # has dp=4 sqrt(gamma) p(1-p)dW and eventual P(p_infinity=1)=p0.
    p0, gamma, t = 0.3, 1., 2.
    return {"p0":p0,"gamma":gamma,"t":t,
            "both_ensemble_coherence":float(np.sqrt(p0*(1-p0))*np.exp(-2*gamma*t)),
            "random_phase_every_trajectory_p":p0,
            "collapse_diffusion_limit_p_values":[0,1],
            "collapse_diffusion_limit_probability_p_equals_1":p0,
            "epistemic_status":"Analytic standard unraveling counterexample, not an experiment or a new Born-rule derivation."}


if __name__ == '__main__':
    report = {"status":"exploratory partial results; PC-308 NOT solved",
              "covariance_frontier":covariance_frontier(),
              "finite_reservoir":finite_reservoir(),
              "unraveling_witness":unraveling_witness()}
    text = json.dumps(report,indent=2)
    (ROOT/'results.json').write_text(text+'\n')
    print(text)
