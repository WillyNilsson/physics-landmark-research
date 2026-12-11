"""Independent root check: optimizing one cat is not optimizing every record.

Enumerates all 496 unordered computational-basis pairs for five qubits,
using exact SymPy arithmetic. No stochastic simulation is used.
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path
import sympy as sp

ROOT=Path(__file__).resolve().parent


def spectrum(c):
    n=c.rows
    states=list(itertools.product([-1,1],repeat=n))
    counts={}
    witnesses={}
    rates=[]
    for i,x in enumerate(states):
        for y in states[i+1:]:
            delta=sp.Matrix([a-b for a,b in zip(x,y)])
            rate=sp.simplify((delta.T*c*delta)[0]/2)
            label=str(rate)
            counts[label]=counts.get(label,0)+1
            witnesses.setdefault(label,[list(x),list(y)])
            rates.append(rate)
    smallest=min(rates,key=lambda v:float(v))
    return {"pairs":len(rates),"minimum_exact":str(smallest),
            "minimum_numeric":float(smallest),"minimum_witness":witnesses[str(smallest)],
            "rate_multiplicities":counts},smallest


def main():
    n=5
    adjacency=sp.zeros(n)
    for i in range(n):
        adjacency[i,(i+1)%n]=adjacency[(i+1)%n,i]=1
    cov=sp.eye(n)/n+(sp.sqrt(5)-1)*adjacency/10
    cycle,minimum=spectrum(cov)
    independent,ind_min=spectrum(sp.eye(n)/n)
    assert sp.simplify(minimum-2*(7-3*sp.sqrt(5))/5)==0
    assert ind_min==sp.Rational(2,5)
    assert cycle["pairs"]==independent["pairs"]==496
    result={"status":"Exact finite-dimensional stress test; PC-308 remains unresolved.",
            "covariance_trace":1,"cycle5":cycle,"independent":independent,
            "cycle_to_independent_minimum_ratio_exact":str(sp.simplify(minimum/ind_min)),
            "cycle_to_independent_minimum_ratio_numeric":float(minimum/ind_min),
            "universal_theorem":"At fixed trace(C)=c>0, min over all distinct binary records of Gamma_C <= 2c/n. Uniform independent C=(c/n)I attains this bound. This holds for any allowed graph because diagonal covariance is feasible.",
            "nonuniform_energy_version":"For every nonzero transverse field h_i, max_C min_pair Gamma_C / epsilon(C) = 1/sum_i |h_i|. A constant diagonal covariance attains the bound.",
            "proof":"Pairs differing at one site have rate 2*C_ii. Thus the minimum over all pairs is at most 2*min_i C_ii <= 2*trace(C)/n. For uniform diagonal C, every distinct pair differs at one or more sites, with rate 2*c*HammingDistance/n, so the minimum equals 2*c/n.",
            "interpretation":"The C5 advantage concerns the specified opposite-cat coherence. It does not improve the worst-case distinction of arbitrary pointer records, and in this example makes that rate smaller."}
    (ROOT/"record_rate_audit.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k not in ['cycle5','independent']},indent=2))
    print(json.dumps({"cycle_minimum":cycle["minimum_exact"],"independent_minimum":independent["minimum_exact"],"pairs_per_case":496},indent=2))


if __name__=="__main__":
    main()
