#!/usr/bin/env python3
"""Precision, convention, symmetry and independent-master tests of mass phase."""
from __future__ import annotations
import json
from pathlib import Path
import mpmath as mp
from compute_gaugeless_mass_phase import model,coefficients,evaluate,Masters
HERE=Path(__file__).resolve().parent


def strings(x):
    if isinstance(x,dict):return {k:strings(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [strings(v) for v in x]
    if isinstance(x,(mp.mpf,mp.mpc)):return mp.nstr(x,42)
    return x


def run(dps=85,variant='physical'):
    D,y,v=model(dps,variant)
    co,zeros=coefficients(D,y,v)
    result=evaluate(D,y,co,vev=v)
    result['omitted_scalar_insertion_coefficient_audit']=zeros
    return D,y,v,co,result


def main():
    prec={}
    for dps in [50,80,110]:
        _,_,_,_,out=run(dps)
        prec[str(dps)]=out['mass_phase']
    high=prec['110']
    assert abs(prec['50']-high)<mp.mpf('1e-43')
    assert abs(prec['80']-high)<mp.mpf('1e-73')
    D,y,v,co,physical=run(85)
    assert abs(physical['mass_phase']-high)<mp.mpf('1e-77')
    assert abs(high-mp.mpf('6.21659143580855995300752838888135670728321724673e-27'))<mp.mpf('1e-68')
    for val in physical['one_loop_audit'].values():assert val<mp.mpf('1e-70')
    for val in physical['omitted_scalar_insertion_coefficient_audit'].values():assert val<mp.mpf('1e-70')
    scale={}
    for mu in [mp.mpf(1000),mp.mpf(1000000)]:
        a=evaluate(D,y,co,mu=mu,vev=v)['mass_phase']
        assert abs(a-high)<mp.mpf('1e-77')
        scale[str(int(mu))]=a
    variants={}
    for name in ['conjugate','rephased','unitary','real','degenerate_up']:
        _,_,_,_,out=run(85,name)
        a=out['mass_phase']
        want=-high if name=='conjugate' else high if name=='rephased' else mp.mpf(0)
        assert abs(a-want)<mp.mpf('1e-77'),(name,mp.nstr(a),mp.nstr(want))
        variants[name]=a
    fixture_path=HERE/'tsil_master_audit.json'
    fixture=json.loads(fixture_path.read_text())
    errs=[]
    for row in fixture['fixtures']:
        mass=list(map(mp.mpf,row['masses_squared']))
        m=Masters(mp.mpf(row['mu_squared']))
        func={'I':m.I,'U':m.U,'M':m.M}[row['kind']]
        got=func(*mass);ref=mp.mpf(row['TSIL_real'])
        err=abs(got-ref)/max(abs(ref),mp.mpf(1))
        assert err<mp.mpf(row['relative_or_absolute_tolerance'])
        errs.append(err)
    # A finite diagram sum is reported as a numerical calculation, not an
    # interval bound. The sum of absolute contributions documents conditioning.
    result={
        'status':'Completed finite scalar-Yukawa p=0 mass-phase calculation; not total QCD theta matching',
        'scope':{'theory':'SM Higgs doublet plus three down-singlet VLQs in the fixed renormalizable mass benchmark; electroweak and new gauge couplings set to zero for this coefficient; singlet-scalar fluctuations excluded',
                 'scheme':'MSbar, zero external momentum, fixed stationary vev, tree masses in loops',
                 'mu_GeV':'100000','higgs_mass_parameter_GeV':'125',
                 'phase_convention':'theta minus arg det four-component Dirac mass; the symmetric Weyl mass is its complex conjugate',
                 'included':'Both up and full six-state down chirality-flip traces, all four real Higgs components; all M and nested V terms, scalar cubic terms, exact one-loop determinant product zero',
                 'scalar_insertions':'All permitted scalar two-point insertions have real inverse-mass trace by the stated coupling identities; off-diagonal fermion bubbles vanish',
                 'not_included':['Finite-momentum/pole matching','W/Z/new-vector diagrams','CP-breaking singlet scalar fluctuations','Direct G tilde G and higher-dimensional matching','Running/refitted quark masses','A total strong-angle bound']},
        'physical_result':physical,
        'precision_scan':prec,
        'scale_scan_mu_GeV':scale,
        'symmetry_checks':variants,
        'independent_Tsil_master_checks':{'fixture_count':len(errs),'maximum_scaled_discrepancy':max(errs),'fixture_source':fixture_path.name},
        'all_checks_passed':True,
        'verification_kind':'High-precision independent-precision and symmetry checks, analytic identities, and independent official TSIL master-integral fixtures; not interval arithmetic or Lean'}
    (HERE/'gaugeless_mass_phase_results.json').write_text(json.dumps(strings(result),indent=2)+'\n')
    print(json.dumps(strings(result),indent=2))


if __name__=='__main__':main()
