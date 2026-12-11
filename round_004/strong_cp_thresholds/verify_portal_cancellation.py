#!/usr/bin/env python3
"""Exact checks for one explicitly delimited two-loop vertex suborder.

This verifies graph enumeration, SU(2) weights, an integrand factorization,
the log-determinant cancellation, and the known one-loop RG cancellation.
It does NOT evaluate a total strong angle or certify the UV completion.
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np
import sympy as sp

OUT = Path(__file__).resolve().parent
LP = 16 * np.pi**2


def has_bridge(edges, n=4):
    def connected(es):
        visited = {1}
        while True:
            enlarged = visited | {
                v for a, b in es for u, v in [(a, b), (b, a)] if u in visited
            }
            if enlarged == visited:
                return len(visited) == n
            visited = enlarged
    assert connected(edges)
    return any(not connected(edges[:j]+edges[j+1:]) for j in range(len(edges)))


def enumerate_graphs():
    # Vertex labels: 1=Yu, 2=Yu^dagger, 3=YB, 4=C_BdHH.
    # b,c,d,e are Higgs-component indices in the derivation.
    eps = sp.Matrix([[0, 1], [-1, 0]])
    star = [(1, 'b'), (4, 'e')]
    unstar = [(2, 'c'), (3, 'd'), (4, 'e')]
    fermions = [(1, 2), (2, 3), (3, 4)]
    graphs = []
    for ext in unstar:
        remaining = [z for z in unstar if z != ext]
        for perm in itertools.permutations(remaining):
            pairs = list(zip(star, perm))
            edges = [(x[0], y[0]) for x, y in pairs]
            tensor = sp.zeros(2)
            for a, h in itertools.product(range(2), repeat=2):
                total = 0
                for vals in itertools.product(range(2), repeat=4):
                    idx = dict(zip(['b','c','d','e'], vals))
                    if idx[ext[1]] != h:
                        continue
                    if not all(idx[x[1]] == idx[y[1]] for x, y in pairs):
                        continue
                    total += eps[a, idx['b']] * eps[idx['d'], idx['c']]
                tensor[a,h] = total
            assert tensor == tensor[0,0] * sp.eye(2)
            bridge = has_bridge(fermions+edges)
            graphs.append(dict(external_H_vertex=ext[0], Higgs_edges=edges,
                               SU2_weight=int(tensor[0,0]),
                               one_particle_irreducible=not bridge))
    genuine = [g for g in graphs if g['one_particle_irreducible']]
    assert len(graphs) == 6 and len(genuine) == 3
    assert {g['external_H_vertex']:g['SU2_weight'] for g in genuine} == {4:-1,3:1,2:-1}
    return graphs


def exact_integral_reduction():
    k2, p2, kp, e = sp.symbols('k2 p2 kp e', nonzero=True)
    q2 = k2+p2-2*kp
    numerator = -(k2-kp)+kp-p2
    assert sp.expand(numerator+q2) == 0
    # Weighted inner integrands, with a common p^-2 outer kernel.
    weighted = numerator/(k2**2*q2)
    assert sp.cancel(weighted+1/k2**2) == 0
    g11 = sp.gamma(e)*sp.gamma(1-e)**2/sp.gamma(2-2*e)
    g21 = sp.gamma(1+e)*sp.gamma(-e)*sp.gamma(1-e)/sp.gamma(1-2*e)
    assert sp.simplify(sp.expand_func(g21/g11)+(1-2*e)) == 0
    assert sp.expand(-(1-e)+e+(1-2*e)) == 0
    # Unpromoted next lead: retain a common positive Higgs mass h=m_H^2.
    # This is an algebraic identity for these graphs only, not a physical
    # broken-electroweak matching result. The exact massless factorization
    # leaves the following explicit h-proportional remainder.
    h=sp.symbols('h',positive=True)
    massive_sum=(-(k2-kp)/((p2+h)*q2)
                 +kp/(p2*(q2+h))-1/(q2+h)+1/(p2+h))/(k2*(k2+h))
    massive_remainder=h*(kp*(p2+q2)-p2*k2)/(p2*(p2+h)*k2*(k2+h)*q2*(q2+h))
    assert sp.cancel(massive_sum-massive_remainder) == 0
    # With UV and IR poles distinguished the residual is -T I0, not
    # a new irreducible master integral. Keep this explicit in the output.
    return dict(integrand_identity='-I_A+I_B-I_C=-T*I0',
                T='integral d^d k/(k^2)^2; UV and IR origins kept separate',
                dimensional_coefficients=['1-e','e','-(1-2e)'],
                weighted_dimensional_sum='0 exactly',
                arbitrary_scalar_kernel=True,
                unpromoted_positive_Higgs_mass_remainder='h*[kp*(p2+q2)-p2*k2]/[p2*(p2+h)*k2*(k2+h)*q2*(q2+h)]',
                massive_remainder_scope='Three graphs and factorized subtraction only; no physical-angle estimate.')


def determinant_check():
    # Rational, noncommuting matrices, deliberately with a nonzero candidate
    # imaginary trace. This avoids a test that only checks an aligned zero.
    yd = sp.Matrix([[2,1,0],[0,3,1],[1,0,4]])
    hu = sp.Matrix([[3,1,2],[1,5,0],[2,0,7]])
    ds = sp.Matrix([[1+sp.I,2,0],[3*sp.I,0,1],[0,1-sp.I,2]])
    t = sp.Rational(3,7)
    du = t*hu*yd
    dus = t*hu*ds
    direct = sp.trace(yd.inv()*dus)
    cross = sp.trace(yd.inv()*du*yd.inv()*ds)
    assert sp.simplify(direct-cross) == 0
    assert sp.im(direct) != 0
    # One-loop pure-up nontraced flow, including its actual common -3/2
    # coefficient, annihilates P=Yd^-1 YB exactly.
    yb = sp.Matrix([1+sp.I,2,3-sp.I])
    dyd = -sp.Rational(3,2)*hu*yd
    dyb = -sp.Rational(3,2)*hu*yb
    dp = -yd.inv()*dyd*yd.inv()*yb+yd.inv()*dyb
    assert dp == sp.zeros(3,1)
    return dict(nonzero_candidate_imaginary_trace=str(sp.im(direct)),
                mixed_logdet_coefficient=str(sp.simplify(direct-cross)),
                pure_up_RG_derivative_of_Yd_inverse_YB=[str(v) for v in dp])


def benchmark_check():
    # Frozen round003 central inputs; no import of a previous verifier, and
    # no dependence on its JSON path when the curated repository is copied.
    y0 = np.diag([7.462090719559042e-5, .0003490076133471961, .01321])
    hu = np.array([[2.9637480345424726e-7,-1.7123690786779126e-5,.0003756625201832491],
        [-1.7123690786779126e-5,.0012775308469214332,-.029331907526910308],
        [.0003756625201832491,-.029331907526910308,.6780365153123808]])
    r=5.619865660388614; M=3000.; eps=1e-4
    c=1/np.sqrt(1+2*r*r)
    w=r*np.array([1.,1j,0])/np.sqrt(1+2*r*r)
    K=np.eye(3)+(c-1)*np.outer(w,w.conj())/np.vdot(w,w).real
    yd=y0@K; yb=y0@w
    fs=[eps*np.array([1,0,0])@K,-1j*eps*np.array([0,1,0])@K]
    one=[float(M*np.imag(f@np.linalg.solve(yd,yb))) for f in fs]
    candidate=[float(M*np.imag(f@np.linalg.solve(yd,hu@yb))) for f in fs]
    assert max(abs(x) for x in one)<1e-15
    assert abs(sum(candidate))>1e-6
    ms=9.412618297666874e6
    # Exact one-loop full scalar-portal kernel, normalized to remove 1/16pi2.
    kernel=np.log(ms*ms/(M*M))/(ms*ms-M*M)
    # Identity remains true across very different scalar/heavy mass ratios;
    # the equal-mass limit is explicit to avoid a 0/0 numerical artifact.
    ratios=np.array([.01,.1,1.,10.,1e3])
    kernels=[]
    for rr in ratios:
        z=rr*rr
        val=(1. if z==1 else np.log(z)/(z-1))/(M*M)
        assert val>0
        kernels.append(float(val))
    return dict(one_loop_scalar_flavor_invariants_GeV=one,
        candidate_mixed_inverse_Yd_invariants_GeV=candidate,
        candidate_sum_GeV=float(sum(candidate)),
        actual_proven_mixed_vertex_logdet_coefficient=0,
        scalar_portal_kernel_without_loop_factor_GeV_minus2=float(kernel),
        mass_ratio_samples=ratios.tolist(),positive_scalar_kernels=kernels,
        status='No total angle prediction; nonzero candidate invariant is removed by the explicit suborder cancellation.')


def main():
    result=dict(scope='Leading unbroken-electroweak two-loop portal/up vertex suborder only',
        graphs=enumerate_graphs(),integrals=exact_integral_reduction(),
        determinant_and_RG=determinant_check(),benchmark=benchmark_check(),
        uncomputed=['electroweak-suppressed two-loop operators and thresholds',
                    'complete three-loop terms', 'UV-messenger thresholds',
                    'complete physical angle and higher-dimensional-operator RG'])
    (OUT/'portal_results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
