#!/usr/bin/env python3
"""Verify the explicit odd-cycle source factorization and support-span bound.

The analytic argument is in SOURCE_SPAN.md. These finite checks support it;
they are not a proof of the unbounded family or a full PC-308 solution.
"""
from pathlib import Path
import json
import numpy as np
import sympy as sp


def arc_span(indices,n):
    support=set(indices)
    if not support:return 0
    for k in range(1,n+1):
        for start in range(n):
            if support <= {(start+j)%n for j in range(k)}:return k
    raise AssertionError


rows=[]
for n in range(3,62,2):
    theta=np.pi/n;c=np.cos(theta)
    adjacency=np.zeros((n,n))
    for j in range(n):
        adjacency[j,(j+1)%n]=adjacency[(j+1)%n,j]=1
    vectors=[]
    spans=[]
    for j in range(1,n-1):
        a=(-1)**(j-1)*np.sin(theta)/np.sin(j*theta)
        d=np.sin((j+1)*theta)/np.sin(j*theta)
        assert d>0
        vector=np.zeros(n)
        vector[0]=a/np.sqrt(d)
        vector[j]=np.sqrt(d)
        vector[j+1]=1/np.sqrt(d)
        vectors.append(vector)
        spans.append(arc_span([0,j,j+1],n))
    v=np.stack(vectors)
    target=2*c*np.eye(n)+adjacency
    err=float(np.max(np.abs(v.T@v-target)))
    assert err<2e-12
    C=(v.T@v)/(2*n*c)
    assert abs(np.trace(C)-1)<2e-12
    chosen=2*C.sum()
    expected=2*(1+1/c)
    assert abs(chosen-expected)<2e-11
    assert max(spans)==(n+3)//2
    # The optimal continuous Fourier interpolation is negative at pi;
    # independent sources in arcs <=(n+1)/2 could not produce this.
    continuous_at_pi=1-1/c
    assert continuous_at_pi<0
    rows.append({"n":n,"source_count":n-2,"sites_per_source":3,
                 "maximum_shortest_containing_arc":max(spans),
                 "required_minimum_maximum_arc":(n+3)//2,
                 "factorization_max_abs_error":err,
                 "selected_rate":float(chosen),
                 "relative_gain_over_independent_edges":float(chosen/4-1),
                 "continuous_symbol_at_pi":float(continuous_at_pi)})

# Exact five-cycle factorization without square roots of pivots: sum ww^T/d.
n=5;c=sp.cos(sp.pi/5)
K=2*c*sp.eye(n)
for j in range(n):K[j,(j+1)%n]=K[(j+1)%n,j]=1
total=sp.zeros(n)
for j in range(1,n-1):
    a=(-1)**(j-1)*sp.sin(sp.pi/n)/sp.sin(j*sp.pi/n)
    d=sp.sin((j+1)*sp.pi/n)/sp.sin(j*sp.pi/n)
    w=sp.zeros(n,1);w[0]=a;w[j]=d;w[j+1]=1
    total+=w*w.T/d
assert all(sp.simplify(sp.expand_trig(x))==0 for x in total-K)

# Symbolic tridiagonal pivot and anchor recurrences used by the all-n proof.
t,j=sp.symbols("t j",real=True)
recurrence=2*sp.cos(t)-sp.sin(j*t)/sp.sin((j+1)*t)-sp.sin((j+2)*t)/sp.sin((j+1)*t)
assert sp.trigsimp(sp.expand_trig(recurrence))==0

# Anti-periodic boundary correction: an even ring does not admit this exact
# rank-(n-2) factorization with all positive closing edges.
even_residuals=[]
for n in [4,6,8,10]:
    t=np.pi/n;c=np.cos(t);A=2*c*np.eye(n)
    for j in range(n):A[j,(j+1)%n]=A[(j+1)%n,j]=1
    # It has a negative eigenvalue, so a real Gram decomposition is impossible.
    ev=float(np.linalg.eigvalsh(A)[0]);assert ev<0
    even_residuals.append({"n":n,"minimum_eigenvalue":ev})

result={"status":"All assertions passed",
 "scope":"Exact analytic odd-cycle source-span theorem; finite numerical checks and exact n=5 identity",
 "theorem":"For n=2m+1, sources in arcs <=m+1 and nearest-neighbor total covariance imply Gamma<=4 trace(C). The theta optimum has exact minimum maximum source arc m+2 and can use n-2 three-site sources.",
 "novelty":"Not established; sparse Cholesky, factor width, spectral positivity and covariance-source constraints have established prior art.",
 "odd_cycles":rows,"even_scope_checks":even_residuals,
 "largest_factorization_error":max(x["factorization_max_abs_error"] for x in rows)}
Path(__file__).with_name("source_span_results.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
