#!/usr/bin/env python3
"""Exact checks for a two-boson background-field representation.

This verifies Wick and background-insertion algebra plus one actual scalar
spin-curvature numerator coefficient. It is not a three-loop theta result.
"""
from __future__ import annotations

from collections import Counter
import itertools
import json
from pathlib import Path

import sympy as s
from verify_ew_closure import fixture, vertices, zero

HERE=Path(__file__).resolve().parent


def canonical(word):
    # Species are summed, so the dummy labels A,B may be interchanged.
    choices=[]
    for w in [word,tuple('B' if x=='A' else 'A' for x in word)]:
        choices.extend(w[i:]+w[:i] for i in range(len(w)))
    return min(choices)


def wick():
    pairings=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
    classes=Counter()
    for pairs in pairings:
        w=['']*4
        for label,pair in zip('AB',pairs):
            for i in pair:w[i]=label
        classes[''.join(canonical(tuple(w)))]+=1
    assert classes=={'AABB':2,'ABAB':1}
    return {'Gaussian_pairings':3,'cyclic_multiplicities':dict(classes),
            'Euclidean_minus_logdet_coefficients':{'adjacent':'1/2','crossed':'1/4'},
            'fermion_loop_count':1,'added_boson_propagators':2,
            'total_Feynman_loops':3}


def source_placements():
    # A finite noncommuting matrix identity checks the Dyson coefficient,
    # not a choice of gamma5 prescription for an anomalous field theory.
    A=s.Matrix([[2,1],[0,3]])
    B=s.Matrix([[0,1],[2,1]])
    C=s.Matrix([[1,0],[1,-1]])
    V=s.Matrix([[1,2],[0,1]])
    W=s.Matrix([[0,1],[-1,3]])
    R=A.inv();R1=-R*B*R;R2=-R*C*R
    R12=R*B*R*C*R+R*C*R*B*R
    gamma=[V,W,V,W]
    def product(parts):
        result=s.eye(2)
        for g,p in zip(gamma,parts):result=result*g*p
        return result
    total=s.zeros(2);count=0
    for i in range(4):
        parts=[R]*4;parts[i]=R12
        total+=product(parts);count+=2
    for i,j in itertools.combinations(range(4),2):
        for first,second in [(R1,R2),(R2,R1)]:
            parts=[R]*4;parts[i]=first;parts[j]=second
            total+=product(parts);count+=1
    # An independent truncated bivariate multiplication, including all
    # matrix terms before taking a trace.
    coeff={(0,0):s.eye(2)}
    prop={(0,0):R,(1,0):R1,(0,1):R2,(1,1):R12}
    for g in gamma:
        next_coeff={}
        for (i,j),x in coeff.items():
            for (k,l),y in prop.items():
                if i+k<=1 and j+l<=1:
                    key=(i+k,j+l)
                    next_coeff[key]=next_coeff.get(key,s.zeros(2))+x*g*y
        coeff=next_coeff
    zero(total-coeff[1,1]);assert count==20
    return {'ordered_two_distinct_source_insertions':count,
            'same_segment_distributions':4,'different_segment_distributions':6,
            'single_source_quadratic_distributions':10,
            'noncommuting_bivariate_product_identity_exact':True,
            'scope':'Dyson/placement algebra; no physical gamma5, renormalization or momentum integral has been evaluated.'}


def spin_curvature_coefficient():
    # A concrete term from the scalar crossed graph, rather than a free
    # word in H. Keep the four actual momentum-dependent fermion resolvents.
    V,Z=fixture();D,U,d,vev,vs=vertices(V)
    replacement=dict(zip(list(D.diagonal()),map(s.Integer,[2,3,5,7,11])))
    replacement[vev]=s.Integer(20)
    D=D.subs(replacement)
    CA=vs['h']['chiral'][1].subs(replacement)
    CB=vs['G1']['chiral'][1].subs(replacement)
    p=s.Matrix([1,2]);k=s.Matrix([3,1]);q=s.Matrix([-2,4])
    squared=[r.dot(r) for r in [p,p+k,p+k+q,p+q]]
    resolvents=[(z*s.eye(5)+D*D).inv() for z in squared]
    # Both spin-curvature insertions on the first segment produce R0^3.
    def coefficient(A,B,Rs):
        return s.factor(s.im(s.trace(A*D*Rs[0]**3*B*D*Rs[1]*A*D*Rs[2]*B*D*Rs[3])))
    value=coefficient(CA,CB,resolvents)
    assert value!=0
    _,_,_,_,vc=vertices(s.conjugate(V))
    CP=coefficient(vc['h']['chiral'][1].subs(replacement),
                   vc['G1']['chiral'][1].subs(replacement),resolvents)
    zero(value+CP)
    phases=s.diag(1,s.I,-1,s.I,1)
    rephased=coefficient(phases.H*CA*phases,phases.H*CB*phases,resolvents)
    zero(rephased-value)
    # Only for recording a finite pointwise boson denominator. Their
    # actual values do not enter the nonzero flavor assertion.
    # g=3/5 and v=20 give m_G=m_W=6 in Feynman gauge.
    bosons=(q.dot(q)+13**2)*(k.dot(k)+6**2)
    return {'ordinary_scalar_endpoints':['h','G1','h','G1'],
            'fermion_masses':['2','3','5','7','11'],'vev':'20',
            'example_boson_masses':{'h':'13','G1':'6'},
            'fermion_squared_momenta':[str(x) for x in squared],
            'boson_squared_momenta':{'h':str(q.dot(q)),'G1':str(k.dot(k))},
            'spin_insertions':'Both sigma.G insertions on first fermion segment; mass-numerator part only',
            'CP_odd_flavor_coefficient_exact':str(value),
            'with_example_boson_denominators_exact':str(s.factor(value/bosons)),
            'CP_conjugation_flips_sign':True,
            'fermion_rephasing_invariant':True,
            'physical_amplitude_or_theta':False,
            'missing':['other chirality and slash numerators','orbital background terms and all placements',
                       'remaining topologies and counterterms','regulated momentum integrals and anomaly normalization'],
            'interpretation':'A nonzero component of an actual three-loop numerator. It neither proves nor bounds the summed direct matching coefficient.'}


def main():
    result={'status':'explicit but unevaluated two-boson direct representation',
            'Wick_pairings':wick(),'background_placements':source_placements(),
            'actual_scalar_numerator_diagnostic':spin_curvature_coefficient(),
            'direct_matching_completed':False,'all_checks_passed':True}
    text=json.dumps(result,indent=2,sort_keys=True)+'\n'
    (HERE/'direct_representation_results.json').write_text(text)
    print(text,end='')


if __name__=='__main__':main()
