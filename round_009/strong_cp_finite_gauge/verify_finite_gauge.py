#!/usr/bin/env python3
"""Finite gauge mixing, exact-vertex and actual scalar-kernel checks."""
from __future__ import annotations

import json
from pathlib import Path
import mpmath as mp
from finite_gauge_model import finite_model,maxabs,mixed_coefficients
from compute_singlet_mass_phase import evaluate_mixed
from verify_gaugeless_mass_phase import strings

HERE=Path(__file__).resolve().parent


def point(dps=85,xi_new='1',xi_weak='1',integrate=False):
    t=finite_model(dps,xi_new=xi_new,xi_weak=xi_weak)
    M=t['M'];H=M*M.T;Rleft=t['RL'];D=mp.diag(t['md']);Di=mp.diag([1/x for x in t['md']])
    Minv=M**-1
    error=mp.mpf(0);absolute=mp.mpf(0)
    gold_error=mp.mpf(0);gold_absolute=mp.mpf(0)
    zvalues=[mp.mpf(x) for x in ['1e-8','1e-4','1','1e4','1e8','1e12','1e16']]
    count=0
    for r,(a,b,QL,QR) in enumerate(t['charges']):
        J=M*QR*Minv*QL
        Cs=t['goldstone_y'][r][3:9,12:18].conjugate()
        Jc=Rleft*(Cs*Di*Cs*D)*Rleft.T
        for i in range(3):
            Em=mp.matrix([[mp.im(mp.conj(t['V'][i,j])*t['V'][i,k]) for k in range(6)] for j in range(6)])
            E=Rleft*Em*Rleft.T
            for z in zvalues:
                R=(z*mp.eye(6)+H)**-1
                for A in [J*R*E*R,J*R*H*E*R]:
                    error=max(error,abs(mp.fsum(A[j,j] for j in range(6))))
                # Absolute component sums establish that the contraction has
                # nonzero terms; the zero is not due to absent CP coefficients.
                B=R*E*R
                absolute=max(absolute,mp.fsum(abs(J[j,k]*B[k,j]) for j in range(6) for k in range(6)))
                for C in [Jc,H*Jc]:
                    A=C*R*E*R
                    gold_error=max(gold_error,abs(mp.fsum(A[j,j] for j in range(6))))
                    gold_absolute=max(gold_absolute,mp.fsum(abs(C[j,k]*B[k,j]) for j in range(6) for k in range(6)))
                count+=1
    # Numerical mass eigenproblem is independently checked in coordinate
    # space, including unequal R_xi Goldstone eigenvalues and Ward vertices.
    a=t['audit']
    assert max(a['Gamma_orthonormality_residual'],a['potential_Goldstone_null_residual'],
               a['Rxi_Goldstone_eigen_residual'],a['coordinate_derivative_vs_Ward_vertex_residual'])<mp.mpf('1e-45')
    assert max(error,gold_error)<mp.power(10,-dps+20)
    assert absolute>mp.mpf('1e-20') and gold_absolute>mp.mpf('1e-20')
    out={'dps':dps,'gauge_and_Goldstone_audit':a,
         'vector_resolvent_CP_trace_maximum':error,
         'vector_nonzero_component_absolute_sum_maximum':absolute,
         'Goldstone_resolvent_CP_trace_maximum':gold_error,
         'Goldstone_nonzero_component_absolute_sum_maximum':gold_absolute,
         'vector_mass_up_flavor_momentum_combinations':count}
    if integrate:
        co=mixed_coefficients(t['D'],t['y'],t['classes'])
        out['actual_finite_mass_scalar_kernel_calculation']=evaluate_mixed(t['D'],t['y'],co,t['scalar_m2'],t['classes'])
        assert abs(out['actual_finite_mass_scalar_kernel_calculation']['mass_phase_mixed'])<mp.power(10,-dps+15)
        out['nonzero_nested_CP_coefficient_maximum']=max(abs(mp.im(c)) for (typ,key),c in co.items() if typ.startswith('V'))
        assert out['nonzero_nested_CP_coefficient_maximum']>mp.mpf('1e-16')
    return out


def main():
    runs=[point(65,integrate=True),point(90,integrate=True),
          point(80,xi_new='3',xi_weak='7',integrate=True)]
    result={'status':'Finite unequal-mass Goldstones and new-vector mass-phase trace identities verified',
            'runs':runs,
            'scope':'Aligned neutral-SM embedding at delta=.1, finite gA=gT=.01, K_AT=.01, zero leading Y/new mixing. Actual scalar-only mixed M/V kernels are evaluated at finite Goldstone masses. Vector cancellation is established by the separate exact arbitrary-kernel proof, not a massless-vector formula. Direct topological matching, ordinary EW crossed diagrams, quality insertions and higher radiative orders are excluded.',
            'verification_kind':'High-precision finite-gauge diagonalization, independent coordinate-vs-Ward vertex test, nontrivial resolvent contractions, and actual scalar-kernel integration; exact proof in verify_finite_gauge_identities.py',
            'all_checks_passed':True}
    (HERE/'finite_gauge_results.json').write_text(json.dumps(strings(result),indent=2)+'\n')
    print(json.dumps(strings(result),indent=2))


if __name__=='__main__':main()
