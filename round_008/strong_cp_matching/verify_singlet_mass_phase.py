#!/usr/bin/env python3
"""Numerical mixed-singlet cancellation lead, plus exact-support diagnostics."""
from __future__ import annotations
import json
from pathlib import Path
import mpmath as mp
from compute_singlet_mass_phase import singlet_model,mixed_coefficients,evaluate_mixed
from verify_gaugeless_mass_phase import strings
HERE=Path(__file__).resolve().parent


def run(dps=85,delta=mp.mpf(1)):
    D,y,v,sm,classes,audit=singlet_model(dps,delta)
    co=mixed_coefficients(D,y,classes)
    out=evaluate_mixed(D,y,co,sm,classes)
    coefmax={t:max(abs(mp.im(c)) for (tag,k),c in co.items() if tag==t)
             for t in ['M1','M2','M4','V1','V2','V4']}
    out['CP_coefficient_maxima']=coefmax
    return D,y,v,sm,classes,co,audit,out


def main():
    precision={}
    for dps in [65,85,110]:
        _,_,_,_,_,_,_,r=run(dps)
        # A floating-point cancellation check, not an interval or a theorem.
        assert abs(r['mass_phase_mixed'])<mp.power(10,-dps-5)
        precision[str(dps)]={'sum':r['mass_phase_mixed'],'parts':r['parts']}
    D,y,v,sm,classes,co,audit,r=run(85)
    scales={}
    for mu in [mp.mpf(1000),mp.mpf(1000000)]:
        rr=evaluate_mixed(D,y,co,sm,classes,mu=mu)
        assert abs(rr['mass_phase_mixed'])<mp.mpf('1e-88')
        scales[str(int(mu))]=rr['mass_phase_mixed']
    # The interaction homothety multiplies every mixed coefficient by delta^2.
    # Test the coefficients, since dividing two numerically zero sums is meaningless.
    _,_,_,_,_,co_small,_,small=run(85,mp.mpf('.1'))
    coeff_scale=max(abs(co_small[key]-mp.mpf('.01')*value) for key,value in co.items())
    assert coeff_scale<mp.mpf('1e-60')
    result={
        'status':'Numerically tested mixed scalar mass-phase zero; analytic nested cancellation established in the separate exact certificate',
        'theory_scope':'Same renormalizable benchmark with all electroweak and both new U(1) gauge couplings set to zero; two new physical global Goldstone modes remain massless. Tree scalar Hessian, zero tree H-singlet portals; all EW vevs retained in exact fermion masses.',
        'included':'Every M/V fermion-selfenergy term with one charged-Higgs line and one new neutral-singlet line, and corresponding one-loop logdet cross term. Purely neutral sectors have the down-sector CP-prime symmetry; no mixed scalar cubic exists at zero tree portals.',
        'excluded':['Finite-new-gauge Rxi Goldstone masses and vector/ghost graphs','General portal or quality perturbations','Direct gluonic/topological matching','Full total strong angle'],
        'scalar_audit':audit,
        'physical_delta_one_result':r,
        'precision_scan':precision,
        'scale_scan_mu_GeV':scales,
        'delta_one_tenth_result':small['mass_phase_mixed'],
        'delta_squared_coefficient_scaling_residual':coeff_scale,
        'interpretation':'The nonzero nested coefficients are up to about3.26e-12 before loop kernels. Their numerical sums tend to zero with working precision. The separate polynomial/Frechet certificate proves the cancellation; these outputs remain numerical evidence.',
        'analytic_certificate':'../strong_cp_quantum_vacuum/MIXED_NESTED_ZERO.md',
        'analytic_certificate_verifier':'../strong_cp_quantum_vacuum/verify_nested_resolvent_zero.py',
        'all_checks_passed':True}
    (HERE/'singlet_mass_phase_results.json').write_text(json.dumps(strings(result),indent=2)+'\n')
    print(json.dumps(strings(result),indent=2))


if __name__=='__main__':main()
