#!/usr/bin/env python3
"""Exact anomaly and operator audit of a neutral-SM gauge re-embedding.

This changes the model's gauge currents. It is not a change of basis among
the previously gauged A,T,Y generators. It computes no strong-angle amplitude.
"""
from __future__ import annotations

from itertools import combinations_with_replacement, product
from pathlib import Path
import json
import sympy as s

HERE = Path(__file__).resolve().parent
R = s.Rational


def fields(neutral):
    # name, chirality (+ left, - right), generations, color, weak, Y, old A, T
    rows = [
        ('Q_L', 1,3,3,2,R(1,6),1,0),
        ('u_R',-1,3,3,1,R(2,3),1,0),
        ('d_R',-1,3,3,1,-R(1,3),1,0),
        ('L_L', 1,3,1,2,-R(1,2),-3,0),
        ('e_R',-1,3,1,1,-1,-3,0),
        ('nu_R',-1,3,1,1,0,-3,0),
        ('D_L',1,1,3,1,-R(1,3),2,1),
        ('D_R',-1,1,3,1,-R(1,3),1,1),
        ('E_L',1,1,3,1,R(1,3),-2,-1),
        ('E_R',-1,1,3,1,R(1,3),-1,-1),
        ('F_L',1,2,3,1,-R(1,3),0,0),
        ('F_R',-1,2,3,1,-R(1,3),0,0),
    ]
    new = {'Q_L':0,'u_R':0,'d_R':0,'L_L':0,'e_R':0,'nu_R':0,
           'D_L':1,'D_R':0,'E_L':-1,'E_R':0,'F_L':-1,'F_R':-1}
    return [dict(name=n, chir=ch, gen=g, col=c, weak=w,
                 q=[s.sympify(y),s.sympify(new[n] if neutral else a),s.sympify(t)])
            for n,ch,g,c,w,y,a,t in rows]


def anomalies(fs):
    ans = {}
    axes = ('Y','A','T')
    for i,axis in enumerate(axes):
        ans['gravity^2 '+axis] = sum(f['chir']*f['gen']*f['col']*f['weak']*f['q'][i] for f in fs)
        ans['SU3^2 '+axis] = sum(f['chir']*f['gen']*f['weak']*R(1,2)*f['q'][i] for f in fs if f['col']==3)
        ans['SU2^2 '+axis] = sum(f['chir']*f['gen']*f['col']*R(1,2)*f['q'][i] for f in fs if f['weak']==2)
    for inds in combinations_with_replacement(range(3),3):
        ans[' '.join(axes[i] for i in inds)] = sum(
            f['chir']*f['gen']*f['col']*f['weak']*s.prod(f['q'][i] for i in inds) for f in fs)
    ans['SU3^3'] = sum(f['chir']*f['gen']*f['weak'] for f in fs if f['col']==3)
    assert len(ans)==20 and all(s.simplify(x)==0 for x in ans.values())
    return {k:str(x) for k,x in ans.items()}


def charge_data(fs):
    return {f['name']:s.Matrix(f['q'][1:]) for f in fs}


def operator_checks():
    old,new = charge_data(fields(False)),charge_data(fields(True))
    scalars = {'X':(1,0),'chi':(4,2),'eta1':(2,1),'eta2':(2,1)}
    monomials = {'1':s.zeros(2,1)}
    for n,q in scalars.items():
        monomials[n]=s.Matrix(q)
        monomials[n+'*']=-s.Matrix(q)
    # All entries in the down matrix have the same shift of A on both ends.
    left = ['Q_L']*3+['D_L','F_L','F_L']
    right = ['d_R']*3+['D_R','F_R','F_R']
    count=0
    for l,r in product(left,right):
        assert old[l]-old[r] == new[l]-new[r]
        count+=1
    for l,r in [('Q_L','u_R'),('Q_L','d_R'),('L_L','e_R'),
                ('L_L','nu_R'),('E_L','E_R')]:
        assert old[l]-old[r] == new[l]-new[r]
    # For arbitrary scalar exponents the entire selection polynomial agrees.
    z=s.symbols('nX nXc nchi nchic ne1 ne1c ne2 ne2c', integer=True, nonnegative=True)
    charge=sum((n*q for n,q in zip(z,list(monomials.values())[1:])),s.zeros(2,1))
    for l,r in product(left,right):
        assert s.expand(charge-old[l]+old[r])==s.expand(charge-new[l]+new[r])
    catalog={}
    for l,r in product(['D_L','F_L'],['d_R','D_R','F_R']):
        allowed=[n for n,q in monomials.items() if q-new[l]+new[r]==s.zeros(2,1)]
        catalog[l+' -> '+r]=allowed
    catalog['E_L -> E_R']=[n for n,q in monomials.items() if q-new['E_L']+new['E_R']==s.zeros(2,1)]
    qH=s.zeros(2,1)
    catalog['Q_L H -> d_R,D_R,F_R']=[r for r in ['d_R','D_R','F_R']
        if qH-new['Q_L']+new[r]==s.zeros(2,1)]
    assert catalog=={
        'D_L -> d_R':[], 'D_L -> D_R':['X'],
        'D_L -> F_R':['eta1','eta2'], 'F_L -> d_R':['X*'],
        'F_L -> D_R':[], 'F_L -> F_R':['1'],
        'E_L -> E_R':['X*'], 'Q_L H -> d_R,D_R,F_R':['d_R']}
    # The nontrivial residual parity in T is unchanged.
    assert all(int(q[1])%2==0 for n,q in scalars.items() if n in ['X','chi'])
    assert all(int(q[1])%2==1 for n,q in scalars.items() if n.startswith('eta'))
    return {'renormalizable_colored_mass_links':catalog,
            'down_matrix_charge_differences_identical_entries':count,
            'arbitrary_nonnegative_scalar_exponent_selection_identical':True,
            'scalar_charge_lattice_and_T_parity_unchanged':True,
            'up_and_exotic_mass_blocks_selection_identical':True,
            'scope':'All-degree derivative-free colored bilinears with the same Higgs/singlet field content; scalar-only and scalar-GGtilde selection also unchanged.',
            'not_identical':'The neutral nu_R fields now permit a real bare Majorana mass; general multi-fermion and lepton-number-violating operator catalogues are not asserted identical.',
            'potential_warning':'Gauge symmetry still permits eta1-dagger eta2 and chi-dagger eta1 eta2; the aligned scalar boundary is an independent assumption.'}


def mixing_traces(fs):
    values = {a:sum(f['gen']*f['col']*f['weak']*f['q'][0]*f['q'][i] for f in fs)
              for a,i in [('YAprime',1),('YT',2)]}
    assert values=={'YAprime':s.Integer(2),'YT':s.Integer(-4)}
    assert 2*values['YAprime']+values['YT']==0
    return {**{k:str(v) for k,v in values.items()},
            'Weyl_beta_b_Ya':{'A_prime':str(R(2,3)*values['YAprime']),
                             'T':str(R(2,3)*values['YT'])},
            'trace_free_direction':'2 A_prime + T',
            'qualification':'One vanishing UV trace does not remove finite split-mass thresholds or the other gauge direction.'}


def main():
    fs=fields(True)
    result={'claim':'Anomaly-free new-gauge charges neutral on all Standard Model fields preserve the colored mass and scalar selection rules.',
            'new_charge_table':{f['name']:[str(x) for x in f['q']] for f in fs},
            'old_anomalies':anomalies(fields(False)), 'new_anomalies':anomalies(fs),
            'SU2_doublet_count':sum(f['gen']*f['col'] for f in fs if f['weak']==2),
            'operators':operator_checks(), 'kinetic_mixing':mixing_traces(fs),
            'physical_scope':'Different gauged currents, not a basis change of the old theory. No physical theta calculation in this verifier.'}
    assert result['SU2_doublet_count']%2==0
    txt=json.dumps(result,indent=2)+'\n'
    (HERE/'neutral_embedding_results.json').write_text(txt)
    print(txt,end='')


if __name__=='__main__':
    main()
