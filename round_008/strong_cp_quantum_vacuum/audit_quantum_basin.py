#!/usr/bin/env python3
"""Independent numerical implementation/normalization audit, not the proof gate.

Compare the new small quadratic blocks against the old complete 12-scalar
background-field implementation, retaining the explicit literal-Yu replacement.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import sys
import mpmath as mp

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(ROOT/'round_006/strong_cp_spectrum'))
from verify_zero_mixing_continuation import ZeroMixingModel
from compute_spectrum import spectral_derivatives
import verify_quantum_basin as proof
mp.mp.dps=75


def m(x):return mp.mpf(x.numerator)/x.denominator

def matrix(A):return mp.matrix([[m(x.mid()) for x in row] for row in A])

def value(coeff,z):
    a,ai,aij=coeff
    ans=matrix(a)
    for i in range(7):
        ans+=z[i]*matrix(ai[i])
        for j in range(7):ans+=z[i]*z[j]*matrix(aij[i][j])/2
    return ans


def phi(A,const):
    return sum(x*x*(mp.log(x)-const) for x in mp.eigsy(A,eigvals_only=True))


def actual_up():
    O=mp.matrix([[mp.mpf(v) for v in row] for row in [
        ['.9949214278820424','-.10065309676120304','.0005535824578989174'],
        ['.10058286340456901','.9939894882430653','-.04322019032381793'],
        ['.0037999908546732693','.04305637437905258','.9990654176253102']]])
    Yu=O*mp.diag(list(map(mp.mpf,['.00000584','.00295','.8242'])))*O.T
    return m(proof.H2)*Yu*Yu.T


def main():
    sectors=proof.build_sectors()
    model=ZeroMixingModel()
    scale=[model.vsm,mp.sqrt(2)*model.f,mp.sqrt(2)*model.w]+[mp.sqrt(2)*model.u]*4
    ids=[2,4,6,8,9,10,11]
    actual=actual_up()
    oldup=mp.diag([y*y*model.vh**2 for y in model.yu])
    checks=[]
    for sign in (-1,1):
        z=[sign*mp.mpf(i+1)*mp.mpf('1e-8') for i in range(7)]
        z[0]*=10
        q=model.point.copy()
        for i,k in enumerate(ids):q[k]+=scale[i]*z[i]
        block=sum(m(weight)*phi(value(coeff,z),m(cc)) for _,coeff,weight,cc in sectors)/(64*mp.pi**2)
        old=model.loop_parts(q)['total']
        hh=(1+z[0])**2
        corrected=old-12*(phi(actual*hh,mp.mpf('1.5'))-phi(oldup*hh,mp.mpf('1.5')))/(64*mp.pi**2)
        error=abs(block-corrected)
        assert error<mp.mpf('1e-28'),error
        checks.append(dict(point_sign=sign,loop_value_difference_MF4=float(error)))
    # Compare center derivatives with the older independent Frechet routine.
    og,oh=spectral_derivatives(model)
    g=[og['total'][k]*scale[i] for i,k in enumerate(ids)]
    h=[[oh['total'][k,l]*scale[i]*scale[j] for j,l in enumerate(ids)] for i,k in enumerate(ids)]
    def up_derivatives(A):
        ev=mp.eigsy(A,eigvals_only=True)
        grad=sum(4*x*x*(mp.log(x)-1) for x in ev)
        hess=sum(8*x*x*mp.log(x)+4*x*x*(mp.log(x)-1) for x in ev)
        return -12*grad/(64*mp.pi**2),-12*hess/(64*mp.pi**2)
    gn,hn=up_derivatives(actual);go,ho=up_derivatives(oldup)
    g[0]+=gn-go;h[0][0]+=hn-ho
    result_path=HERE/'quantum_basin_results.json'
    data=json.loads(result_path.read_text())
    # JSON center derivatives are diagnostic decimal displays. Exact fraction
    # acceptance occurs in verify_quantum_basin, not in this comparison.
    midpoint=lambda d:mp.mpf(str((d['lower']+d['upper'])/2))
    ge=max(abs(g[i]-midpoint(data['raw_loop_gradient'][i])) for i in range(7))
    he=max(abs(h[i][j]-midpoint(data['raw_loop_hessian'][i][j])) for i in range(7) for j in range(7))
    assert ge<mp.mpf('1e-17') and he<mp.mpf('1e-17'),(ge,he)
    # Rational critical fields reproduce strict stated margins.
    cf=data['exact_rational_certificate'];F=proof.F
    assert F(cf['contraction_upper'])<F(371497,1000000)
    assert F(cf['self_mapping_upper'])<F(524435,1000000)
    assert all(F(e)<F(r) for e,r in zip(cf['coordinate_envelope'],cf['radii']))
    assert F(data['tree_quality']['total_tree_quality_exact_fraction'])<F(data['tree_quality']['certified_upper_fraction'])==F(1125219,10**17)
    out=dict(status='Independent full-operator transfer and derivative audit passed',
        generic_background_value_checks=checks,center_gradient_max_difference_MF4=float(ge),
        center_hessian_max_difference_MF4=float(he),
        nominal_to_literal_up_gradient_change_MF4=float(gn-go),
        nominal_to_literal_up_hessian_change_MF4=float(hn-ho),
        exact_fraction_margin_checks=True,
        proof_source_sha256=hashlib.sha256((HERE/'verify_quantum_basin.py').read_bytes()).hexdigest(),
        quality_envelope_source_sha256=hashlib.sha256((HERE/'quality_envelope.py').read_bytes()).hexdigest(),
        proof_result_sha256=hashlib.sha256(result_path.read_bytes()).hexdigest(),
        reference_sources={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [ROOT/'round_006/strong_cp_spectrum/compute_spectrum.py',ROOT/'round_006/strong_cp_spectrum/verify_zero_mixing_continuation.py']},
        scope='Numerical implementation audit supplements the rational certificate; no new loop orders or quality insertions')
    (HERE/'quantum_basin_audit_results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))

if __name__=='__main__':main()
