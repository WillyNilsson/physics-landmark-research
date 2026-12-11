#!/usr/bin/env python3
"""Exact NB mapping and surviving pure-SM/heavy-fermion diagnostics.

No loop integral or theta coefficient is computed. The displayed CP-odd
invariants are diagnostics of the sector unchanged by the proposed scaling.
"""
from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp
import sympy as sp

HERE = Path(__file__).resolve().parent
mp.mp.dps = 85


def trace(a):
    return sum(a[i, i] for i in range(a.rows))


def maxabs(a):
    return max(abs(a[i, j]) for i in range(a.rows) for j in range(a.cols))


def symbolic_checks():
    d1, d2, d3, md, mf, f, u = sp.symbols('d1 d2 d3 MD MF f u', positive=True)
    full = sp.Matrix([[d1,0,0,0,0,0], [0,d2,0,0,0,0], [0,0,d3,0,0,0],
                      [0,0,0,md,-u,sp.I*u], [f,0,0,0,mf,0], [0,f,0,0,0,mf]])
    phases = sp.diag(1, sp.I, 1, 1, 1, sp.I)
    real_form = sp.simplify(phases.H*full*phases)
    assert sp.im(real_form) == sp.zeros(6)
    assert sp.simplify(phases.H.det()*phases.det()) == 1
    assert sp.factor(full.det()) == d1*d2*d3*md*mf**2
    heavy_block = full[3:, 3:]
    assert sp.factor(heavy_block.det()) == md*mf**2
    delta, lamd, geta, hf = sp.symbols('delta lambda_D g_eta H_F', positive=True)
    c0 = sp.Matrix([[0,0,0,lamd*f,-geta*u,sp.I*geta*u],
                    [hf*f,0,0,0,mf,0], [0,hf*f,0,0,0,mf]])
    scaled = c0.subs({lamd:delta*lamd, geta:delta*geta, hf:delta*hf,
                      f:f/delta, u:u/delta}, simultaneous=True)
    assert sp.simplify(scaled-c0) == sp.zeros(3, 6)
    return dict(
        colored_mass_products_invariant_under_scaling=True,
        heavy_block_determinant=str(sp.factor(heavy_block.det())),
        full_down_determinant=str(sp.factor(full.det())),
        exact_down_rephasing='diag(1,i,1,1,1,i) on both down L and R',
        transformed_down_matrix=[[str(x) for x in row] for row in real_form.tolist()],
        transformed_down_matrix_real=True,
        note='Extend the second-family rephasing vectorially to u_R as well as the up component of Q_L; the full color transformation then has no anomalous phase. Yu generally becomes complex.',
        pure_down_heavy_CP_odd_invariants='0 exactly in this aligned texture')


def kinetic_mixing_check():
    chi = sp.symbols('chi', real=True)
    delta, gY, gA, JY, JA, m0 = sp.symbols('delta gY gA JY JA m0', real=True)
    norm = sp.sqrt(1-chi**2)
    kinetic = sp.Matrix([[1, chi], [chi, 1]])
    transform = sp.Matrix([[1, -chi/norm], [0, 1/norm]])
    assert sp.simplify(transform.T*kinetic*transform-sp.eye(2)) == sp.zeros(2)
    currents = transform.T*sp.Matrix([gY*JY, delta*gA*JA])
    fixed_limit = sp.simplify(currents[1].subs(delta, 0))
    assert fixed_limit == -chi*gY*JY/norm
    scaled_limit = sp.limit(currents[1].subs(chi, delta*chi), delta, 0)
    assert scaled_limit == 0
    vector_mass2 = sp.simplify((transform.T*sp.diag(0,m0**2)*transform)[1,1])
    assert sp.cancel(vector_mass2-m0**2/(1-chi**2)) == 0
    return dict(
        canonical_massive_vector_current=str(currents[1]),
        fixed_hypercharge_mixing_delta_zero_current=str(fixed_limit),
        hypercharge_mixing_scaled_with_delta_limit='0',
        canonical_mass_squared=str(vector_mass2),
        consequence='The pure-SM-boson limit requires hypercharge/new-vector kinetic mixing to vanish too. The parent homothety scales it with delta; new/new mixing may stay fixed.')


def numerical_checks():
    mh = mp.mpf('374.5152576900933')
    ratio = mp.mpf('5.619865660388614')
    eps = mp.mpf('0.1')
    mf = mp.mpf('100000')
    f = eps*mf
    u02 = (ratio*mh)**2*(1+eps**2)/eps**2
    u = mp.sqrt(u02/(1-2*u02/mf**2))
    md = mh*mp.sqrt(1+2*u*u/mf**2)
    yd = [mp.mpf(s) for s in ['.00007462090719559042', '.0003490076133471961', '.01321']]
    y0 = mp.diag([yd[0]*mp.sqrt(1+eps**2), yd[1]*mp.sqrt(1+eps**2), yd[2]])
    O = mp.matrix([[mp.mpf(x) for x in row] for row in [
        ['.9949214278820424','-.10065309676120304','.0005535824578989174'],
        ['.10058286340456901','.9939894882430653','-.04322019032381793'],
        ['.0037999908546732693','.04305637437905258','.9990654176253102']]])
    yu = O*mp.diag([mp.mpf(s) for s in ['.00000584','.00295','.8242']])*O.T
    hu = yu*yu.H
    C = mp.matrix([[0,0,0,md,-u,mp.j*u],
                   [f,0,0,0,mf,0], [0,f,0,0,0,mf]])
    masses2, U = mp.eighe(C*C.H)
    masses = [mp.sqrt(x) for x in masses2]
    assert all(masses[i] < masses[i+1] for i in range(2))
    R = C.H*U*mp.diag([1/x for x in masses])
    orth_error = maxabs(R.H*R-mp.eye(3))
    assert orth_error < mp.mpf('1e-75')
    Yfull = mp.matrix(3,6)
    for i in range(3):
        Yfull[i,i] = y0[i,i]
    YB = Yfull*R
    YB_gram = YB*YB.H
    Hd = Yfull*Yfull.H-YB_gram
    assert max(abs(YB[2,j]) for j in range(3)) == 0
    assert maxabs(Hd+YB_gram-y0*y0.H) < mp.mpf('1e-80')
    H = YB.H*YB
    Hu_heavy = YB.H*hu*YB
    H_eigs = mp.eighe(H, eigvals_only=True)
    opnorm = mp.sqrt(H_eigs[H_eigs.rows-1])
    frob2 = mp.re(trace(H))
    M_inv = mp.diag([1/x for x in masses])
    left_mix2 = mp.re(mp.mpf(246)**2/2*trace(M_inv*H*M_inv))
    I26 = []
    for a in range(3):
        y = YB[:,a]
        I26.append(mp.im((y.H*(Hd*hu-hu*Hd)*y)[0]))
    logF = mp.diag([mp.log(x*x/mf**2) for x in masses])
    squareF = mp.diag([x*x/mf**2 for x in masses])
    comm = Hu_heavy*H-H*Hu_heavy
    i_log = mp.im(trace(comm*logF))
    i_square = mp.im(trace(comm*squareF))
    assert abs(i_log) > mp.mpf('1e-23')
    pure_heavy_cycle = mp.im(H[0,1]*H[1,2]*H[2,0])
    assert abs(pure_heavy_cycle) < mp.mpf('1e-85')
    textnum = lambda x: mp.nstr(x, 32)
    return dict(
        reference_MF_GeV=textnum(mf), reference_f_GeV=textnum(f),
        reference_eta_magnitude_GeV=textnum(u), reference_MD_GeV=textnum(md),
        H_zero_heavy_singular_masses_GeV=[textnum(x) for x in masses],
        exotic_E_mass_GeV=textnum(f),
        right_heavy_vectors_orthonormality_error=textnum(orth_error),
        YB_frobenius_norm_squared=textnum(frob2),
        YB_operator_norm=textnum(opnorm),
        YB_column_norms=[textnum(mp.sqrt(mp.re(H[a,a]))) for a in range(3)],
        YB_third_Q_row='0 exactly',
        leading_left_heavy_mixing_frobenius_norm_squared=textnum(left_mix2),
        Hu_12=textnum(hu[0,1]),
        Im_Ya_dagger_comm_Hd_Hu_Ya=[textnum(x) for x in I26],
        Im_trace_comm_YBHuYB_YBYB_log_M2=textnum(i_log),
        Im_trace_comm_YBHuYB_YBYB_M2_over_MF2=textnum(i_square),
        pure_heavy_Im_H12H23H31_numerical_residual=textnum(pure_heavy_cycle),
        all_diagnostics_unchanged_under_fixed_mass_scaling=True,
        warning='The CP-odd values are representative invariants with specified weight functions, not loop coefficients, theta predictions or upper bounds.')


def main():
    result = dict(
        claim='Exact mapping of the decoupled surviving fermion/SM sector to a three-down-singlet Nelson-Barr theory',
        symbolic=symbolic_checks(), kinetic_mixing=kinetic_mixing_check(),
        diagnostics=numerical_checks(),
        literature_scope={
            'primary':'Valenti and Vecchi, arXiv:2105.09122v2, sections 2.2-2.3 and appendix B',
            'applicable':'Absence of nondecoupling analytic two-loop terms with any number of down-singlet mediators in the surviving renormalizable SM-plus-VLQ sector.',
            'not_implied':'Absence of vev-suppressed/nonanalytic two-loop W/Z/Higgs terms, absence of mixed three-loop invariants, or a numerical total-angle bound.'},
        unchanged_SM_interactions=['gluon, photon and hypercharge couplings of all colored fermions',
                                  'weak currents induced by fixed Higgs/heavy mixing',
                                  'Yd,Yu,YB and the ordinary Higgs self-coupling'],
        not_computed=['model-specific irreducible loop functions',
                      'full two-loop broken-electroweak matching',
                      'a rigorous total theta bound'])
    text = json.dumps(result, indent=2)+'\n'
    (HERE/'decoupling_residual_results.json').write_text(text)
    print(text, end='')


if __name__ == '__main__':
    main()
