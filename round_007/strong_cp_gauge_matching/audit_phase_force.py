#!/usr/bin/env python3
"""Independent numerical audit of the sibling charged-Goldstone phase force.

Uses the root weak-flavor branch's physical-GeV mass construction, an alternate
dilogarithm expression, and noninfinitesimal direct complex phase points. It
does not import the phase-force verifier or its kernel implementation.
"""
from __future__ import annotations

from pathlib import Path
import importlib.util
import json
import sys
import mpmath as mp

sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
root=HERE.parent
spec=importlib.util.spec_from_file_location('weak_flavor_audit',root/'strong_cp_irreducible'/'verify_weak_flavor_reduction.py')
weak=importlib.util.module_from_spec(spec)
spec.loader.exec_module(weak)
mp.mp.dps=90


def sunset(x,y,q2):
    # Martin (2.26), transformed with the Spence identity. Unlike the sibling
    # implementation, the dilogarithm argument is 1-min(x,y)/max(x,y).
    hi=max(x,y);lo=min(x,y)
    a=mp.log(hi/q2);b=mp.log(lo/q2)
    return (-(hi-lo)*mp.polylog(2,1-lo/hi)-(hi-lo)*a*a/2-lo*a*b
            +2*hi*a+2*lo*b-mp.mpf('2.5')*(hi+lo))


def tadpole(x,q2):
    return x*(mp.log(x/q2)-1)


def main():
    Mr,dm,um,O,R,RR,V,Z,Yh,Vref,N,v=weak.parameters()
    vh=v/mp.sqrt(2);q2=mp.mpf('100000')**2
    X=[m*m for m in um];Y=[m*m for m in dm]
    norm=3/(16*mp.pi**2)**2/vh**2
    def compact(x,y,scale):
        return (x+y)*tadpole(x,scale)*tadpole(y,scale)+(x-y)**2*sunset(x,y,scale)
    def A(scale):
        return 2*norm*sum(O[0,i]*O[1,i]*R[0,j]*R[1,j]*compact(X[i],Y[j],scale)
                          for i in range(3) for j in range(6))
    amplitude=A(q2)
    phaseP=mp.diag([1,mp.j,1,1,1,mp.j])
    original=phaseP*Mr*phaseP.H
    def direct(alpha,beta):
        M=original.copy()
        M[3,4]*=mp.exp(mp.j*alpha)
        M[3,5]*=mp.exp(mp.j*beta)
        yy,U=mp.eighe(M*M.H)
        current=O.T*U[:3,:]
        val=mp.mpf(0)
        for i in range(3):
            for j in range(6):
                x,y=X[i],yy[j]
                I=sunset(x,y,q2)
                ffs=tadpole(x,q2)*tadpole(y,q2)+(x+y)*I
                barffs=2*I
                # Evaluate the two Weyl contributions separately here.
                val+=abs(current[i,j])**2*((x+y)*ffs-2*x*y*barffs)
        return norm*val
    alpha=mp.mpf('.17');beta=mp.mpf('-.23')
    direct_A=(direct(alpha,beta)-direct(-alpha,-beta))/(2*mp.sin(beta-alpha))
    assert abs(direct_A-amplitude)<mp.mpf('1e-60')
    scale_derivative=(A(4*q2)-amplitude)/mp.log(4)
    peer=json.loads((root/'strong_cp_vacuum_quality'/'phase_force_results.json').read_text())['gaugeless_two_loop']
    reported=mp.mpf(peer['A_GeV4'])
    report_scale=mp.mpf(peer['dA_dlog_mu_squared_GeV4'])
    # Literal input sources have independently reconstructed rounded matrices;
    # this compares finite reported numbers, not their printed extra digits.
    assert abs(amplitude-reported)<mp.mpf('1e-18')
    assert abs(scale_derivative-report_scale)<mp.mpf('1e-18')
    result={'claim':'Independent read-only numerical review of the charged-Goldstone phase-force coefficient, not theta.',
            'method':'Physical-GeV weak-flavor mass matrices; complementary dilogarithm; separate FFS/barFFS direct complex-phase evaluation.',
            'A_GeV4':mp.nstr(amplitude,45),
            'direct_complex_phase_points':[['.17','-.23'],['-.17','.23']],
            'direct_phase_difference_error_GeV4':mp.nstr(abs(direct_A-amplitude),20),
            'dA_dlog_mu2_from_finite_factor_four_GeV4':mp.nstr(scale_derivative,45),
            'difference_from_sibling_A_GeV4':mp.nstr(abs(amplitude-reported),20),
            'difference_from_sibling_scale_derivative_GeV4':mp.nstr(abs(scale_derivative-report_scale),20),
            'qualification':'Confirms the specified gaugeless zero-tree-portal potential subcalculation; no gauge completion or total-angle claim.'}
    text=json.dumps(result,indent=2)+'\n'
    (HERE/'phase_force_audit_results.json').write_text(text)
    print(text,end='')


if __name__=='__main__':
    main()
