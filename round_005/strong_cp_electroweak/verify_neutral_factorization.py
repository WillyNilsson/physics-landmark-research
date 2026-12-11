#!/usr/bin/env python3
"""Scoped neutral-scalar/up factorization in the unbroken, linear-H sector.

This excludes portals, gauge links, extra down-Higgs Yukawas and internal vevs.
It is not a proof that every two-loop strong-CP contribution vanishes.
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent


def allowed_words(vertices):
    transitions = {
        'U': ('Q', 'u'), 'Udag': ('u', 'Q'),
        'Y': ('Q', 'D'), 'Ydag': ('D', 'Q'), 'S': ('D', 'D'),
    }
    accepted = []
    for word in sorted(set(itertools.permutations(vertices))):
        state = 'Q'
        for vertex in word:
            start, end = transitions[vertex]
            if state != start:
                break
            state = end
        else:
            if state == 'D':
                accepted.append(word)
    return accepted


def crosses(chord, cut):
    a, b = sorted(chord)
    return a <= cut < b


def topology_checks():
    words = allowed_words(['U', 'Udag', 'Y', 'S', 'S'])
    assert words == [('U', 'Udag', 'Y', 'S', 'S')]
    word = words[0]
    cut = word.index('Y')
    scalar_chord = (3, 4)
    placements = []
    for external, higgs_chord in [('Y', (0, 1)), ('Udag', (0, 2))]:
        assert not crosses(higgs_chord, cut)
        assert not crosses(scalar_chord, cut)
        placements.append(dict(external_H_at=external, higgs_chord=higgs_chord,
                               scalar_chord=scalar_chord,
                               fermion_bridge_after_Y=True))
    tadpole_words = allowed_words(['U', 'Udag', 'Y', 'S'])
    assert tadpole_words == [('U', 'Udag', 'Y', 'S')]

    # A permitted species word with two additional down-Higgs vertices.
    extra = ('U', 'Udag', 'Y', 'S', 'Ydag', 'Y', 'S')
    assert extra in allowed_words(list(extra))
    chords = [(0, 5), (2, 4), (3, 6)]
    assert all(any(crosses(chord, cut) for chord in chords)
               for cut in range(len(extra)-1))
    # SU(2) factor for these Higgs chords and external H at Udag is -delta.
    eps = sp.Matrix([[0, 1], [-1, 0]])
    assert eps * eps == -sp.eye(2)
    original_loops = (4 + 2) - 5 + 1
    extra_loops = (6 + 3) - 7 + 1
    two_vevs_loops = (6 + 2) - 7 + 1
    assert (original_loops, extra_loops, two_vevs_loops) == (2, 3, 2)
    return dict(allowed_open_words=words, external_H_placements=placements,
                neutral_tadpole_open_word=tadpole_words[0],
                closed_up_factor='Tr(Yu Yu_dagger), real',
                extra_down_Yukawa_pair_example=extra,
                extra_example_Higgs_and_scalar_chords=chords,
                extra_example_SU2_factor='-delta_external_indices',
                loop_counts=dict(original=original_loops,
                                 extra_pair=extra_loops,
                                 extra_pair_with_two_vevs=two_vevs_loops))


def determinant_checks():
    u, s = sp.symbols('u s', real=True)
    h11, h12, h22 = sp.symbols('h11 h12 h22', real=True)
    left = sp.Matrix([[1+u*h11, u*h12, 0],
                      [u*h12, 1+u*h22, 0], [0, 0, 1]])
    # General scalar-corrected full block. Its entries may be complex;
    # no use is made of a Schur expansion or of Hermiticity of this matrix.
    entries = sp.symbols('z0:9')
    full = sp.Matrix(3, 3, entries)
    left_det = sp.expand(left.det())
    assert sp.expand((left * full).det() - left_det * full.det()) == 0
    assert sp.im(left_det) == 0
    assert left_det.subs(u, 0) == 1

    # Exact complex example: the mixed term alone has a nonzero imaginary
    # part. A Hermitian right normalization and common left factor cancel it.
    M = sp.Matrix([[1, 0, 0], [0, 2, 0], [1, sp.I, 3]])
    L = sp.Matrix([[1, 1, 0], [1, 2, 0], [0, 0, 0]])
    K = sp.Matrix([[0, sp.I, 1], [-sp.I, 0, sp.I], [1, -sp.I, 0]])
    assert L == L.H and K == K.H
    Sigma = M*K
    M_inv = M.inv()
    a, b = M_inv*L*M, M_inv*Sigma
    direct = sp.simplify(sp.trace(M_inv*L*Sigma))
    logarithm_product = sp.simplify(sp.trace((a*b+b*a)/2))
    assert direct == sp.Rational(1, 3)-sp.Rational(7, 3)*sp.I
    assert direct-logarithm_product == 0
    complete = M+s*Sigma+u*L*M+u*s*L*Sigma
    assert sp.simplify(complete-(sp.eye(3)+u*L)*M*(sp.eye(3)+s*K)) == sp.zeros(3)
    assert sp.expand(complete.det()-M.det()*(sp.eye(3)+u*L).det()
                     *(sp.eye(3)+s*K).det()) == 0
    # Strict neutral mass corrections confined to heavy-left rows.
    q0, q1, q2 = sp.symbols('q0 q1 q2')
    strict = sp.Matrix([[0, 0, 0], [0, 0, 0], [q0, q1, q2]])
    assert L*strict == sp.zeros(3)
    assert sp.simplify(sp.trace((M_inv*L*M)*(M_inv*strict))) == 0
    return dict(common_left_determinant=str(left_det),
                exact_general_block_identity='det(L_u M_S)=det(L_u) det(M_S)',
                real_near_identity_left_determinant=True,
                complex_example_isolated_mixed_trace=str(direct),
                complex_example_logdet_product=str(logarithm_product),
                mixed_logdet_coefficient='0 exactly',
                heavy_left_row_only_case='0 separately')


def main():
    result = dict(
        claim='Scoped five-Yukawa neutral-scalar/up linear-H vertex factorization',
        hypotheses=['unbroken electroweak theory', 'one external Higgs',
                    'two up Yukawa vertices', 'one down-Higgs Yukawa vertex',
                    'two neutral-scalar Yukawa vertices coupling only down singlets',
                    'full heavy/light mass blocks and matched subtraction retained'],
        excluded=['scalar-Higgs portals', 'gauge links', 'extra down-Higgs Yukawa pairs',
                  'internal Higgs-vev insertions', 'higher-dimensional couplings',
                  'a theorem about every two-loop physical-theta graph'],
        topology=topology_checks(), determinant=determinant_checks())
    text = json.dumps(result, indent=2)+'\n'
    (HERE/'neutral_factorization_results.json').write_text(text)
    print(text, end='')


if __name__ == '__main__':
    main()
