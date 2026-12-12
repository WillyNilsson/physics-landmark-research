#!/usr/bin/env python3
"""Independent numerical check of the full-kernel positive representation.

Compares derivatives of the analytic sunset master to a positive Schwinger
integral. The uniform inequality itself is proved analytically in the note.
"""
import json
from pathlib import Path
import sys
import mpmath as mp

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'round_008/strong_cp_matching'))
from compute_gaugeless_mass_phase import Masters


def positive_derivative(x,y,s):
    def integrand(t):
        a=t*(1-t);b=t*x+(1-t)*y;c=b/s
        z=(c-a)/a
        if abs(z)<mp.mpf('.02'):
            value=mp.fsum((-z)**k*(k+1)/((k+2)*(k+3)) for k in range(90))/(s*s*a*a)
        else:
            value=((a+c)*mp.log(c/a)-2*(c-a))/(s*s*(c-a)**3)
        return value/2
    return mp.quad(integrand,[0,mp.mpf('.001'),mp.mpf('.1'),mp.mpf('.5'),mp.mpf('.9'),mp.mpf('.999'),1])


def main():
    runs=[]
    for precision in [55,80]:
        mp.mp.dps=precision
        for texts in [('1','4','2'),('.0001','2','3')]:
            x,y,s=map(mp.mpf,texts)
            def master(a,b,c):return Masters(mp.mpf(1))._I(a,b,c)
            derivative=-(mp.diff(master,(x,y,s),(1,1,1))
                         +mp.diff(master,(x,y,s),(2,0,1))/2
                         +mp.diff(master,(x,y,s),(0,2,1))/2)
            integral=positive_derivative(x,y,s)
            residual=abs(derivative-integral)/integral
            upper=2*(1/x+1/y)/s
            assert derivative>0 and integral<upper
            assert residual<mp.mpf('1e-40')
            runs.append(dict(dps=precision,masses_squared=texts,
                master_derivative=mp.nstr(derivative,precision-5),
                positive_parameter_integral=mp.nstr(integral,precision-5),
                relative_difference=mp.nstr(residual,8),
                integral_over_analytic_upper=mp.nstr(integral/upper,18)))
    result=dict(status='Analytic full sunset-kernel derivative agrees with positive Schwinger representation',runs=runs,
                role='Consistency check only; the continuum inequality is proved by positive-domain integration bounds, not these points')
    (HERE/'direct_kernel_audit_results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
