#!/usr/bin/env python3
"""Independent exact algebra audit of the phase and SVD transport arguments.

This program does not reuse the envelope implementation's symbolic tests.
Unit-modulus phases are represented by nonzero z with conjugate 1/z.
"""
import hashlib
import json
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def zero(matrix):
    assert all(sp.cancel(x) == 0 for x in matrix)


def main():
    h, x, r1, r2, m1, m2, d, f, u, v = sp.symbols(
        "h x r1 r2 m1 m2 d f u v", positive=True)
    z1, z2 = sp.symbols("z1 z2", nonzero=True)
    phase = sp.diag(1/z1, 1/z2, 1, 1/z1, 1/z2)
    complex_mass = sp.Matrix([[m1*h, 0, 0, 0, 0], [0, m2*h, 0, 0, 0],
        [0, 0, d*x, -u*r1*z1, -u*r2*z2], [f*x, 0, 0, 1, 0], [0, f*x, 0, 0, 1]])
    real_mass = sp.Matrix([[m1*h, 0, 0, 0, 0], [0, m2*h, 0, 0, 0],
        [0, 0, d*x, -u*r1, -u*r2], [f*x, 0, 0, 1, 0], [0, f*x, 0, 0, 1]])
    zero(phase.inv()*complex_mass*phase-real_mass)
    assert sp.factor(complex_mass.det()) == m1*m2*d*h*h*x

    def rotate(z):
        cosine, sine = (z+1/z)/2, (z-1/z)/(2*sp.I)
        R = sp.Matrix([[cosine, -sine], [sine, cosine]])
        zero(R.T*R-sp.eye(2))
        return R

    xp, xm = sp.zeros(5), sp.zeros(5)
    xp[2, 2] = xm[2, 2] = d/(sp.sqrt(2)*f)
    xp[3, 0] = xp[4, 1] = 1/sp.sqrt(2)
    xm[3, 0] = xm[4, 1] = -1/sp.sqrt(2)
    ch = sp.diag(m1/v, m2/v, 0, 0, 0)
    for C in (xp, xm, ch):
        zero(phase.inv()*C*phase-C)

    E1, E2 = sp.zeros(5), sp.zeros(5)
    E1[2, 3], E2[2, 4] = 1/sp.sqrt(2), 1/sp.sqrt(2)
    # Original canonical pairs: (Re eta1, Im eta1), (Re eta2, Im eta2).
    for z, lab, expected in [(z1, [-E1, -sp.I*E1], [-E1, -sp.I*E1]),
                             (z2, [-sp.I*E2, E2], [-sp.I*E2, E2])]:
        R = rotate(z)
        for j in range(2):
            transformed = phase.inv()*(lab[0]*R[0, j]+lab[1]*R[1, j])*phase
            zero(transformed-expected[j])

    M0 = real_mass.subs({h:1, x:1, r1:1, r2:1})
    DL, DR = sp.diag(h/(x*r1), h/(x*r2), 1, 1/r1, 1/r2), sp.diag(x*r1, x*r2, x, r1, r2)
    zero(DL*M0*DR-real_mass)
    zero(real_mass-M0-((sp.eye(5)-DL.inv())*real_mass+M0*(DR-sp.eye(5))))
    zero(real_mass.T-M0.T-((sp.eye(5)-DR.inv())*real_mass.T+M0.T*(DL-sp.eye(5))))

    si, sj, C, D, A, B, W, Z = sp.symbols("si sj C D A B W Z")
    eq1, eq2 = sj*C-si*D-sj*A-si*B, sj*D-si*C-sj*W-si*Z
    expectedC = (sj*sj-si*si)*C-sj*sj*A-si*sj*(B+W)-si*si*Z
    expectedD = (sj*sj-si*si)*D-sj*sj*W-si*sj*(A+Z)-si*si*B
    assert sp.expand(sj*eq1+si*eq2-expectedC) == 0
    assert sp.expand(sj*eq2+si*eq1-expectedD) == 0

    # The odd congruence norm is the norm of one rectangular block. Squaring
    # the symmetric dilation gives the two usual singular-value matrices.
    Cblock = sp.Matrix(sp.symbols("b0:6")).reshape(2, 3)
    dilation = sp.zeros(5)
    dilation[:2, 2:] = Cblock
    dilation[2:, :2] = Cblock.T
    square = sp.diag(Cblock*Cblock.T, Cblock.T*Cblock)
    zero(dilation*dilation-square)

    # Check that the formal phase substitution is an ordinary unitary
    # vectorial basis change on an exact rational nontrivial fixture.
    phases = {z1:(sp.Rational(3)+4*sp.I)/5, z2:(sp.Rational(5)+12*sp.I)/13}
    U = phase.subs(phases)
    zero(U.H*U-sp.eye(5))
    zero(U.H*complex_mass.subs(phases)*U-real_mass)

    result = dict(
        status="Exact moving-frame and relative-singular-vector algebra passed",
        arbitrary_unit_modulus_eta_phases=True,
        vectorial_rephasing_has_no_axial_mass_phase=True,
        mass_determinant="m1*m2*d*h^2*x",
        all_seven_nonzero_neutral_Yukawa_vertices_transport_exactly=True,
        eta_plane_rotations_are_constant_linear_fluctuation_frames=True,
        two_sided_positive_diagonal_deformation=True,
        both_relative_singular_vector_equations=True,
        CP_odd_dilation_square_identity=True,
        rational_nontrivial_unitary_fixture=True,
        scope="Algebraic audit of the uniform theorem, not a random-sampling proof of the enclosures or an audit of higher-dimensional fermionic vertices.",
        source_sha256={str(Path(__file__).relative_to(ROOT)):hashlib.sha256(Path(__file__).read_bytes()).hexdigest()})
    (HERE/"moving_frame_audit_results.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
