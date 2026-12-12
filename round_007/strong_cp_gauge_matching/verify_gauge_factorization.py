#!/usr/bin/env python3
"""Finite checks of the neutral-SM leading new-vector/Higgs cancellation.

Topology and full determinant identities are checked; no uncomputed loop
coefficient is replaced by a flavor invariant. Internal EW vevs are excluded.
"""
from __future__ import annotations

from itertools import permutations
from pathlib import Path
import json
import sympy as s

HERE=Path(__file__).resolve().parent


def allowed_words(labels, start, end):
    transitions={'U':('Q','u'),'Udag':('u','Q'),
                 'Y':('Q','D'),'Ydag':('D','Q'),
                 'V1':('D','D'),'V2':('D','D')}
    out=[]
    for word in permutations(labels):
        state=start
        for label in word:
            a,b=transitions[label]
            if a!=state:
                break
            state=b
        else:
            if state==end:
                out.append(word)
    return out


def topology():
    words=allowed_words(['U','Udag','Y','V1','V2'],'Q','D')
    assert len(words)==2
    assert all(w[:3]==('U','Udag','Y') for w in words)
    placements=[]
    for w in words:
        for ext in ('Y','Udag'):
            other='Udag' if ext=='Y' else 'Y'
            hedge=sorted([w.index('U'),w.index(other)])
            vedge=sorted([w.index('V1'),w.index('V2')])
            cut=w.index('Y')
            assert not(hedge[0]<=cut<hedge[1])
            assert not(vedge[0]<=cut<vedge[1])
            placements.append({'word':list(w),'external_H':ext,
                               'H_chord':hedge,'new_boson_chord':vedge,
                               'singlet_bridge_after_vertex':cut})
    closed={}
    for labels in [('U','Udag','V1','V2'),('U','Udag','Y','V1','V2')]:
        loops=sum((allowed_words(labels,a,a) for a in ('Q','u','D')),[])
        assert loops==[]
        closed[' '.join(labels)]=len(loops)
    possible=sum((allowed_words(('U','Udag','Y','Ydag','V1','V2'),a,a)
                  for a in ('Q','u','D')),[])
    assert possible
    return {'open_words':[list(w) for w in words], 'H_placements':placements,
            'no_upstream_new_vector_or_Goldstone_vertex':True,
            'closed_direct_theta_paths_without_down_pair':closed,
            'extra_down_pair_admits_closed_paths':len(possible),
            'qualification':'The enumeration applies to a single fermion component. Disconnected loops, real traced-up terms, tadpoles and counterterms are handled in the proof.'}


def determinant_identity():
    M=s.Matrix([[1,2+s.I,0],[0,2,1],[1,0,3]])
    L=s.Matrix([[2,s.I,0],[-s.I,3,0],[0,0,0]])
    S=s.Matrix([[s.I,1,2],[0,3*s.I,0],[2-s.I,1,0]])
    assert M.det()!=0 and L.H==L
    A=M.inv()*L*M
    B=M.inv()*S
    direct=s.simplify(s.trace(M.inv()*L*S))
    subtraction=s.simplify(s.trace(A*B+B*A)/2)
    assert s.simplify(direct-subtraction)==0
    assert s.im(direct)!=0
    a,b=s.symbols('a b',real=True)
    full=(s.eye(3)+a*L)*(M+b*S)
    assert s.expand(full.det()-(s.eye(3)+a*L).det()*(M+b*S).det())==0
    leftdet=s.expand((s.eye(3)+a*L).det())
    assert s.im(leftdet)==0
    # Primary 1PI statement: the original-Q rows of a gauge/Goldstone mass
    # self-energy vanish. No reducible product is added to the 1PI matrix.
    strictS=s.Matrix([[0,0,0],[0,0,0],[2-s.I,1,3*s.I]])
    assert L*strictS==s.zeros(3)
    strictB=M.inv()*strictS
    strict_cross=s.simplify(s.trace(A*strictB+strictB*A)/2)
    assert strict_cross==0
    return {'primary_1PI_mixed_mass_vertex':'Absent: the sole allowed open-chain graph has a fermion bridge.',
            'primary_1PI_new_mass_correction_Q_rows':'0 exactly',
            'primary_1PI_Lu_Sigma':'0 exactly',
            'primary_1PI_mixed_logdet_product':'0 exactly',
            'auxiliary_common_left_mixed_logdet_residual':'0 exactly',
            'nonzero_isolated_mixed_trace':str(direct),
            'identical_logdet_subtraction':str(subtraction),
            'Hermitian_left_factor_determinant':str(leftdet),
            'general_proof':'For an actual common-left/reducible coefficient: Tr(M^-1 L Sigma) - 1/2 Tr[(M^-1 L M)(M^-1 Sigma)+(M^-1 Sigma)(M^-1 L M)] = 0 by cyclicity.',
            'convention_warning':'The arbitrary-Sigma auxiliary identity is not used to insert L Sigma artificially into a 1PI mass matrix. Canonical field normalization has real positive determinants.'}


def goldstone_rows():
    m1,m2,m3,md,mf,f,u=s.symbols('m1 m2 m3 MD MF f u',positive=True)
    M=s.Matrix([[m1,0,0,0,0,0],[0,m2,0,0,0,0],[0,0,m3,0,0,0],
                [0,0,0,md,-u,s.I*u],[f,0,0,0,mf,0],[0,f,0,0,0,mf]])
    charges={'A_prime':(s.diag(0,0,0,1,-1,-1),s.diag(0,0,0,0,-1,-1)),
             'T':(s.diag(0,0,0,1,0,0),s.diag(0,0,0,1,0,0))}
    out={}
    for name,(ql,qr) in charges.items():
        mismatch=ql*M-M*qr
        assert mismatch[:3,:]==s.zeros(3,6)
        out[name]={'original_Q_rows_zero':True,
                   'nonzero_rows':[[str(x) for x in mismatch.row(i)] for i in range(3,6)]}
    P=s.diag(1,s.I,1,1,1,s.I)
    assert s.im(P.H*M*P)==s.zeros(6)
    assert all(P.H*q*P==q for pair in charges.values() for q in pair)
    return {'charge_mismatch':out,'pure_down_mass_and_gauge_sector_real_in_common_basis':True,
            'scope':'Goldstone Yukawas are proportional to QL M-M QR; the same endpoint restriction holds for every real vector/Goldstone linear combination.'}


def main():
    result={'claim':'The leading unbroken-EW new-vector/Higgs mixed mass phase vanishes for the neutral-SM re-embedding at zero tree hypercharge mixing.',
            'topology':topology(),'determinant':determinant_identity(),
            'Goldstones_and_CP':goldstone_rows(),
            'direct_matching':'No analytic direct pure-gluon coefficient exists at the single-down-spurion mixed-up monomial. Pure-down gauge/Higgs classes are CP-prime even; extra down pairs or external Higgs backgrounds are separate orders.',
            'kinetic_mixing_counting':'One-loop-generated hypercharge mixing first restores the missing mixed-up endpoint with an extra radiative order; it is not set to zero to all orders.',
            'exclusions':['additional internal EW vev insertions',
                          'higher-dimensional derivative/dipole operators',
                          'additional Yukawa pairs or scalar-Higgs connecting interactions',
                          'arbitrary O(1) boundary hypercharge mixing',
                          'a claim of a total strong-angle bound']}
    text=json.dumps(result,indent=2)+'\n'
    (HERE/'gauge_factorization_results.json').write_text(text)
    print(text,end='')


if __name__=='__main__':
    main()
