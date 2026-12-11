#!/usr/bin/env python3
"""Finite-volume diagnostics for an exactly soluble dilute-instanton gas.

This is not a QCD simulation or a Physics Commons problem checker.
Run: python explore_sector_cutoffs.py
Uses mpmath only; output values are high precision numerical diagnostics.
"""
from pathlib import Path
import json, math
import mpmath as mp

ROOT=Path(__file__).resolve().parent
mp.mp.dps=160

def rate(c):
    return c*mp.asinh(c)-mp.sqrt(1+c*c)+1

def sample(x,K,theta):
    x,theta=mp.mpf(x),mp.mpf(theta)
    terms=[mp.exp(-x)*mp.besseli(q,x) for q in range(K+1)]
    z=terms[0]+2*mp.fsum(terms[q]*mp.cos(q*theta) for q in range(1,K+1))
    zp=-2*mp.fsum(q*terms[q]*mp.sin(q*theta) for q in range(1,K+1))
    mass=terms[0]+2*mp.fsum(terms[1:])
    true=mp.exp(x*(mp.cos(theta)-1))
    rel=abs(z/true-1)
    relative_bound=2*mp.exp(-x*(rate(mp.mpf(K+1)/x)-(1-mp.cos(theta))))
    susceptibility=2*mp.fsum(q*q*terms[q] for q in range(1,K+1))/(x*mass)
    return dict(x=str(x),K=K,theta=mp.nstr(theta,40),kept_probability=mp.nstr(mass,40),
        exact_Z=mp.nstr(true,40),truncated_Z=mp.nstr(z,40),
        sign=int(mp.sign(z)),relative_error=mp.nstr(rel,40),
        chernoff_relative_error_bound=mp.nstr(relative_bound,40),
        exact_CP_response=mp.nstr(mp.sin(theta),40),
        truncated_CP_response=mp.nstr(-zp/(x*z),40) if z>0 else None,
        normalized_susceptibility_at_zero=mp.nstr(susceptibility,40),
        satisfies_error_bound=bool(rel<=relative_bound*(1+mp.mpf('1e-50'))))

def main():
    data=[]
    for x in [2,10,50,100]:
        cuts=sorted(set([1,math.ceil(3*math.sqrt(x)),math.ceil(6*math.sqrt(x)),x,math.ceil(mp.mpf('2.3')*x)]))
        for K in cuts:
            for theta in [mp.mpf('1.0'),mp.pi]:
                row=sample(x,K,theta)
                data.append(row)
                assert row['satisfies_error_bound']
    threshold=mp.findroot(lambda c:rate(c)-2, (2,3))
    out=dict(model='DIGA/Skellam diagnostic, not full QCD', precision_decimal_digits=mp.mp.dps,
        rate_function='c asinh(c) - sqrt(1+c^2) + 1',
        sufficient_uniform_cutoff_slope=mp.nstr(threshold,50),cases=data)
    (ROOT/'sector_cutoff_results.json').write_text(json.dumps(out,indent=2)+'\n')
    lines=['# Sector cutoff numerical diagnostics','',
        'Model: exact dilute-instanton-gas (Skellam) generating function. No QCD or neutron-EDM claim.',
        '',f'Uniform sufficient asymptotic cutoff slope: {mp.nstr(threshold,18)}.',
        '', '| x | K | theta | kept mass | sign Z_K | relative error | response |',
        '|---:|---:|---:|---:|---:|---:|---:|']
    for row in data:
        if row['x'] not in ['2.0','100.0']: continue
        vals=[row['x'],row['K'],mp.nstr(mp.mpf(row['theta']),5),mp.nstr(mp.mpf(row['kept_probability']),9),row['sign'],mp.nstr(mp.mpf(row['relative_error']),5),mp.nstr(mp.mpf(row['truncated_CP_response']),7) if row['truncated_CP_response'] else 'undefined (negative partition)']
        lines.append('| '+' | '.join(map(str,vals))+' |')
    (ROOT/'NUMERICAL_RESULTS.md').write_text('\n'.join(lines)+'\n')
    print('\n'.join(lines))
    print('All',len(data),'cases satisfy the proved Chernoff bound.')
if __name__=='__main__':main()
