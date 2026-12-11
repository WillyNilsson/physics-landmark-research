"""Exact-generator numerical checks for a restricted PC-911 research lead.

This verifies finite-state identities. It does NOT solve the glass transition.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
import scipy
import scipy.linalg as la
import sympy as sp

ROOT = Path(__file__).resolve().parent


def generators(n: int, c: float):
    states = ((np.arange(2**n)[:, None] >> np.arange(n)) & 1).astype(float)
    pi = np.prod(np.where(states == 1, c, 1-c), axis=1)
    matrices = [np.zeros((2**n, 2**n)) for _ in range(3)]
    east, flips, exchange = matrices
    for x, state in enumerate(states):
        for i in range(n):
            y = x ^ (1 << i)
            rate = c if state[i] == 0 else 1-c
            east[x, y] += rate * (1 if i == 0 else state[i-1])
            flips[x, y] += rate
        for i in range(n-1):
            if state[i] != state[i+1]:
                y = x ^ (1 << i) ^ (1 << (i+1))
                exchange[x, y] += 1
    for q in matrices:
        q[np.diag_indices_from(q)] = -q.sum(axis=1)
    sqrt_pi = np.sqrt(pi)
    basis = la.null_space(sqrt_pi[None, :])
    symmetric = [-sqrt_pi[:, None]*q/sqrt_pi[None, :] for q in matrices]
    reduced = [basis.T @ a @ basis for a in symmetric]
    observables = {
        "total_excitation": states.sum(axis=1),
        "last_site": states[:, -1],
        "alternating_excitation": states @ ((-1.0)**np.arange(n)),
    }
    gs = {}
    for name, obs in observables.items():
        g = basis.T @ (sqrt_pi * (obs - pi @ obs))
        gs[name] = g / la.norm(g)
    errors = {
        "stationarity_max": max(float(np.max(np.abs(pi @ q))) for q in matrices),
        "detailed_balance_max": max(float(np.max(np.abs(s-s.T))) for s in symmetric),
        "row_sum_max": max(float(np.max(np.abs(q.sum(axis=1)))) for q in matrices),
    }
    return reduced, gs, errors


def analyze(a, b, g):
    aval, avec = la.eigh(a)
    ainvhalf = (avec / np.sqrt(aval)) @ avec.T
    k = ainvhalf @ b @ ainvhalf
    lam, u = la.eigh((k+k.T)/2)
    w = (u.T @ ainvhalf @ g)**2
    # Roundoff may put exactly zero generalized eigenvalues just below zero.
    assert lam.min() > -1e-8 * max(1, lam.max())
    lam = np.maximum(0, lam)
    tau0 = float(np.sum(w))
    mu1 = float(w @ lam / tau0)
    mu2 = float(w @ (lam**2) / tau0)
    rows = []
    worst = 0.0
    smallest_curvature_margin = math.inf
    for eps in [0.0, 1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 0.1, 1.0, 10.0]:
        d = 1+eps*lam
        spectral = float(np.sum(w/d))
        direct = float(g @ la.solve(a+eps*b, g, assume_a="pos"))
        relative = abs(direct-spectral)/direct
        worst = max(worst, relative)
        derivatives = [float((-1)**order * math.factorial(order)
                            * np.sum(w*lam**order/d**(order+1))) for order in range(5)]
        curvature_margin = derivatives[0]*derivatives[2] - 2*derivatives[1]**2
        smallest_curvature_margin = min(smallest_curvature_margin,
                                        curvature_margin/max(1, abs(derivatives[0]*derivatives[2])))
        jensen_floor = tau0/(1+eps*mu1)
        assert direct + 1e-7*max(1, direct) >= jensen_floor
        for order, derivative in enumerate(derivatives):
            assert (-1)**order * derivative >= -1e-8
        rows.append({"epsilon": eps, "tau": direct, "speedup": tau0/direct,
                     "jensen_floor": jensen_floor, "relative_spectral_error": relative})
    return {"tau_zero": tau0, "mean_generalized_rate": mu1,
            "rate_heterogeneity_cv_squared": mu2/mu1**2-1 if mu1 else 0,
            "max_spectral_relative_error": worst,
            "minimum_normalized_curvature_margin": smallest_curvature_margin,
            "instantaneous_generator_action_norm": float(la.norm(b @ g)), "rows": rows}


def exact_two_site():
    c, e = sp.symbols("c e", positive=True)
    states = [(0,0), (1,0), (0,1), (1,1)]
    pi = sp.Matrix([(1-c)**2, c*(1-c), c*(1-c), c**2])
    q, k = sp.zeros(4), sp.zeros(4)
    for x, state in enumerate(states):
        for i in range(2):
            y = x ^ (1 << i)
            q[x,y] += (c if state[i] == 0 else 1-c) * (1 if i == 0 else state[0])
        if state[0] != state[1]:
            k[x, x ^ 1 ^ 2] += 1
    for matrix in [q,k]:
        for x in range(4):
            matrix[x,x] = -sum(matrix[x,y] for y in range(4) if y != x)
    f = sp.Matrix([sum(s)-2*c for s in states])
    # Rank-one stationary projector makes the full-space Poisson system invertible.
    projector = sp.ones(4,1)*pi.T
    u = (-q-e*k+projector).inv()*f
    variance = (f.T*sp.diag(*list(pi))*f)[0]
    tau = sp.factor((f.T*sp.diag(*list(pi))*u)[0]/variance)
    kf = [sp.simplify(v) for v in k*f]
    derivative = sp.factor(sp.diff(tau,e))
    result = {"tau(c,epsilon)": str(tau), "derivative": str(derivative),
              "exchange_generator_on_total_excitation": [str(v) for v in kf],
              "stationarity": [str(sp.simplify(v)) for v in pi.T*(q+e*k)]}
    assert all(v == 0 for v in kf)
    return result


def main():
    records = []
    for n,c in [(4,0.2),(8,0.2),(8,0.1)]:
        matrices, gs, checks = generators(n,c)
        a = matrices[0]
        record = {"n":n,"excitation_probability":c,"checks":checks,
                  "minimum_base_eigenvalue":float(la.eigvalsh(a)[0]),"interventions":{}}
        for name,b in zip(["unconstrained_flips","nearest_neighbor_exchange"],matrices[1:]):
            record["interventions"][name] = {oname:analyze(a,b,g) for oname,g in gs.items()}
        records.append(record)
    output = {"scope":"Finite one-dimensional East chains with excited left boundary; not bulk liquid data.",
              "numpy":np.__version__,"scipy":scipy.__version__,"sympy":sp.__version__,
              "exact_two_site":exact_two_site(),"experiments":records}
    (ROOT/"resolvent_results.json").write_text(json.dumps(output,indent=2)+"\n")
    print(json.dumps({"exact_two_site":output["exact_two_site"],
       "max_spectral_relative_error":max(x["max_spectral_relative_error"] for r in records
           for m in r["interventions"].values() for x in m.values()),
       "n8_c01_exchange":records[-1]["interventions"]["nearest_neighbor_exchange"]["total_excitation"]},indent=2))


if __name__ == "__main__":
    main()
