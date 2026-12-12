#!/usr/bin/env python3
"""Exact nontrivial isometry fixture for crossed UV/evanescent coefficients.

This supplements, rather than replaces, the general projector argument.
Fermion masses and the spacetime dimension remain arbitrary symbols.
"""
from __future__ import annotations

import itertools,json
from pathlib import Path
import sympy as s
from explore_ew_crossed import dimensional_spin_polynomials

HERE=Path(__file__).resolve().parent


def fixture():
    # A dense complex rational unitary with nonzero quartet phase.
    K=s.Matrix([[1,2,0],[2,-1,3],[0,3,2]])
    U=(s.eye(3)+s.I*K)*(s.eye(3)-s.I*K).inv()
    assert s.simplify(U.H*U-s.eye(3))==s.zeros(3)
    V=U[:2,:];Z=s.simplify(V.H*V)
    quartet=s.simplify(s.im(V[0,0]*s.conjugate(V[0,1])*V[1,1]*s.conjugate(V[1,0])))
    assert quartet!=0
    masses=s.symbols('u1 u2 d1 d2 d3',positive=True)
    Du=s.diag(*masses[:2]);Dd=s.diag(*masses[2:]);D=s.diag(*masses)
    inv=s.diag(*[1/x for x in masses]);v=s.Integer(7)
    ys=[]
    for sign in [None,'neutral_odd','charged_real','charged_imag']:
        C=s.zeros(5)
        if sign is None:C[:2,:2]=Du/v;C[2:,2:]=Z*Dd/v
        elif sign=='neutral_odd':C[:2,:2]=-s.I*Du/v;C[2:,2:]=s.I*Z*Dd/v
        elif sign=='charged_real':C[:2,2:]=V*Dd/v;C[2:,:2]=-V.H*Du/v
        else:C[:2,2:]=s.I*V*Dd/v;C[2:,:2]=s.I*V.H*Du/v
        ys.append([C.H,C])
    g=s.Rational(3,5);gy=s.Rational(4,5);gz=1;sw=s.Rational(16,25)
    vectors=[]
    for factor in [1,-s.I]:
        L=s.zeros(5);L[:2,2:]=g*factor*V/2;L[2:,:2]=L[:2,2:].H
        vectors.append([L,s.zeros(5)])
    L=s.zeros(5);R=s.zeros(5)
    L[:2,:2]=s.eye(2)*(s.Rational(1,2)-2*sw/3)
    R[:2,:2]=-s.eye(2)*2*sw/3
    L[2:,2:]=-Z/2+s.eye(3)*sw/3;R[2:,2:]=s.eye(3)*sw/3
    vectors.append([L,R])
    Q=s.diag(*([s.Rational(2,3)]*2+[-s.Rational(1,3)]*3))*g*gy
    vectors.append([Q,Q])
    vs=[{'name':str(i),'type':'S' if i<4 else 'V','chiral':C} for i,C in enumerate(ys+vectors)]
    return masses,D,inv,vs,quartet


def main():
    masses,D,inv,vs,quartet=fixture();spins=dimensional_spin_polynomials()
    groups={};count=0
    for typ in ['SS','SV','VS','VV']:
        P={b['name']:s.zeros(5) for b in vs if b['type']==typ[1]}
        Q={a['name']:s.zeros(5) for a in vs if a['type']==typ[0]}
        dot=s.Integer(0)
        for A,B in itertools.product(vs,repeat=2):
            if A['type']+B['type']!=typ:continue
            for use in [(1,1,0),(1,0,1),(0,1,1)]:
                data=spins[typ,use];ch=data['chirality'];pol=data['polynomial']
                A1=A['chiral'][ch[0]];B2=B['chiral'][ch[1]]
                A3=A['chiral'][ch[2]];B4=B['chiral'][ch[3]]
                if use==(1,1,0):
                    X=D*B4*inv*A1*B2*A3
                    P[B['name']]+=pol[1]*X
                elif use==(0,1,1):
                    X=D*B2*A3*B4*inv*A1
                    Q[A['name']]+=pol[2]*X
                else:X=inv*A1*B2*D*A3*B4
                dot+=pol[3]*s.trace(X)
        for side,values in [('P',P),('Q',Q)]:
            for name,A in values.items():
                for i in range(5):
                    res=s.factor(s.expand(s.im(A[i,i])))
                    assert res==0,(typ,side,name,i,res)
                    count+=1
        assert s.factor(s.expand(s.im(dot)))==0,typ
        groups[typ]={'every_independent_B_coefficient_zero':True,
                     'constant_dot_pole_coefficient_zero':True}
    out={'status':'Exact crossed UV and evanescent fixture passed',
         'nonzero_fixture_CP_quartet':str(quartet),
         'arbitrary_fermion_mass_symbols':[str(x) for x in masses],
         'dimension_kept_symbolic':True,'independent_B_coefficients_checked':count,
         'sectors':groups,'all_checks_passed':True,
         'scope':'Exact dense two-up/three-down rational complex isometry with arbitrary positive masses and arbitrary D. This independently tests the general projector/Hermiticity pole argument; it is not itself a proof for every isometry or a complete gauge amplitude.'}
    (HERE/'crossed_uv_fixture_results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
