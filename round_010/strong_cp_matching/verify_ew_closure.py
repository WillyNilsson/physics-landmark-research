#!/usr/bin/env python3
"""Exact independent fixtures for the ordinary-EW p=0 mass-phase closure.

The arbitrary-dimension proofs are in EW_MASS_PHASE_CLOSURE.md. These finite
fixtures test their actual matrix contractions; they are not substitutes for
the proofs and do not compute direct G-tilde-G matching.
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path
import sys

import sympy as s

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'round_009' / 'strong_cp_finite_gauge'))
from explore_ew_crossed import cubic_species


def zero(x):
    entries = list(x) if isinstance(x, s.MatrixBase) else [x]
    assert all(s.cancel(s.expand(z)) == 0 for z in entries)


def tr(x):
    return s.trace(x)


def fixture(complex_projector=False):
    # V=Uc O; O consists of two rows of an exact dense real orthogonal
    # matrix. The CP phase is nontrivial while V^dagger V stays real.
    R12 = s.Matrix([[s.Rational(3,5),s.Rational(4,5),0],
                    [-s.Rational(4,5),s.Rational(3,5),0],[0,0,1]])
    R23 = s.Matrix([[1,0,0],[0,s.Rational(5,13),s.Rational(12,13)],
                    [0,-s.Rational(12,13),s.Rational(5,13)]])
    R13 = s.Matrix([[s.Rational(8,17),0,s.Rational(15,17)],[0,1,0],
                    [-s.Rational(15,17),0,s.Rational(8,17)]])
    O = (R12*R23*R13)[:2,:]
    Uc = s.Matrix([[s.Rational(3,5),4*s.I/5],[4*s.I/5,s.Rational(3,5)]])
    V = Uc*O
    if complex_projector:
        # A non-diagonal complex unitary changes Z genuinely, rather than
        # merely rephasing a real Z. The all-isometry one-loop identity and
        # connector theorem cover this larger domain.
        W = s.Matrix([[s.Rational(5,13),0,12*s.I/13],[0,1,0],
                      [12*s.I/13,0,s.Rational(5,13)]])
        V = V*W
    Z = V.H*V
    zero(V*V.H-s.eye(2)); zero(Z*Z-Z)
    return V, Z


def vertices(V):
    Z = V.H*V
    ms = s.symbols('u0 u1 d0 d1 d2', positive=True)
    v = s.symbols('vev', positive=True)
    U=s.diag(*ms[:2]); d=s.diag(*ms[2:]); D=s.diag(*ms)
    def blocks(a,b,c,e):
        return s.BlockMatrix([[a,b],[c,e]]).as_explicit()
    a=s.zeros(2,3); b=s.zeros(3,2)
    Cs=[blocks(U,a,b,Z*d)/v, blocks(-s.I*U,a,b,s.I*Z*d)/v,
        blocks(s.zeros(2),V*d,-V.H*U,s.zeros(3))/v,
        blocks(s.zeros(2),s.I*V*d,s.I*V.H*U,s.zeros(3))/v]
    out={n:{'type':'S','chiral':[C.H,C]} for n,C in
         zip(['h','G0','G1','G2'],Cs)}
    # Rational non-special weak angle. Common real coupling factors cannot
    # affect the zero; these retain all nonzero SM chiral charges.
    g=s.Rational(3,5); gy=s.Rational(4,5); sw2=gy**2
    for name,p in [('W1',1),('W2',-s.I)]:
        L=blocks(s.zeros(2),g*p*V/2,g*s.conjugate(p)*V.H/2,s.zeros(3))
        out[name]={'type':'V','chiral':[L,s.zeros(5)]}
    L=blocks((s.Rational(1,2)-2*sw2/3)*s.eye(2),a,b,
             -Z/2+sw2*s.eye(3)/3)
    R=blocks(-2*sw2*s.eye(2)/3,a,b,sw2*s.eye(3)/3)
    out['Z']={'type':'V','chiral':[L,R]}
    Q=g*gy*s.diag(s.Rational(2,3),s.Rational(2,3),
                  -s.Rational(1,3),-s.Rational(1,3),-s.Rational(1,3))
    out['photon']={'type':'V','chiral':[Q,Q]}
    return D, U, d, v, out


def outer_collapse():
    V,Z=fixture(True);D,U,d,v,vs=vertices(V)
    K=s.diag(U,Z*d)/(v*v)
    signs={'h':1,'G0':-1,'G1':-1,'G2':-1}
    for name,sign in signs.items():
        C=vs[name]['chiral'][1]
        zero(C*D.inv()*C-sign*K)
    return {'all_four_scalar_outer_matrices_exact':True,
            'signs':signs,'common_matrix':'diag(U,Z d)/v^2',
            'fixture_has_complex_projector':Z != s.conjugate(Z)}


def symbolic_resolvents():
    # Fully symbolic symmetric H in three dimensions. Its adjugate keeps
    # this test polynomial, retaining an arbitrary spectral parameter z.
    a,b,c,f,g,h,z,q,l0,l1=s.symbols('a b c f g h z q l0 l1',real=True)
    H=s.Matrix([[a,f,g],[f,b,h],[g,h,c]])
    Z=s.diag(1,1,0);E=s.Matrix([[0,1,0],[-1,0,0],[0,0,0]])
    A=z*s.eye(3)+H; adj=A.adjugate(); determinant=A.det()
    J=Z*H;Jv=q*(l0*s.eye(3)+l1*Z)
    zero(Z*E-E);zero(E*Z-E)
    expressions=[tr(J*adj*E*adj),tr(H*J*adj*E*adj),
                 tr(Jv*adj*E*adj),tr(Jv*adj*H*E*adj)]
    for x in expressions:zero(x)
    zero(H*adj-(determinant*s.eye(3)-z*adj))
    return {'symbolic_symmetric_H_entries':6,
            'spectral_parameter_symbolic':True,
            'four_resolvent_numerators_exactly_zero':True,
            'trace_numerators':[str(s.expand(x)) for x in expressions]}


def one_loop_and_products():
    V,Z=fixture(True);D,U,d,v,vs=vertices(V)
    factors={}; traces={}
    for name,vert in vs.items():
        f=s.diag(*s.symbols('f_'+name+'_0:5',real=True))
        if vert['type']=='S':
            C=vert['chiral'][1];L=C*D*f*C*D.inv()
            zero(L-L.H)
            zero(Z*L[2:,2:]-L[2:,2:])
            zero(L[2:,2:]*Z-L[2:,2:])
        else:
            left,right=vert['chiral'];L=left*D*f*right*D.inv()
        factors[name]=L
        traces[name]=s.expand(tr(L))
        zero(s.im(traces[name]))
    pairs=0
    for name1,name2 in itertools.combinations_with_replacement(factors,2):
        zero(s.im(tr(factors[name1]*factors[name2])))
        pairs+=1
    return {'independent_real_kernel_weights':5*len(vs),
            'one_loop_traces_real':list(vs),
            'all_scalar_left_factors_Hermitian':True,
            'all_down_scalar_factors_Z_supported':True,
            'pair_product_traces_tested':pairs,
            'all_pair_product_traces_real':True,
            'fixture_has_complex_projector':Z != s.conjugate(Z)}


def counterterm_tangent():
    # A general allowed tangent is dV=Au V - V Ad, with anti-Hermitian Au,Ad.
    # Distinct exact generators also give a nontrivial complex dZ. The
    # trace identities are checked with independent real f and df weights.
    V,Z=fixture(True)
    Au=s.Matrix([[2*s.I,1+3*s.I],[-1+3*s.I,-s.I]])
    Ad=s.Matrix([[s.I,2+s.I,3-2*s.I],[-2+s.I,-2*s.I,1+s.I],
                 [-3-2*s.I,-1+s.I,4*s.I]])
    zero(Au+Au.H);zero(Ad+Ad.H)
    dV=Au*V-V*Ad;dZ=dV.H*V+V.H*dV
    zero(dV*V.H+V*dV.H);zero(Z*dZ+dZ*Z-dZ)
    F=s.diag(*s.symbols('fu0:2',real=True))
    dF=s.diag(*s.symbols('dfu0:2',real=True))
    G=s.diag(*s.symbols('fd0:3',real=True))
    dG=s.diag(*s.symbols('dfd0:3',real=True))
    # Down/up charged scalars, neutral scalar, and neutral vector.
    ds=[dV.H*F*V+V.H*dF*V+V.H*F*dV,
        dV*G*V.H+V*dG*V.H+V*G*dV.H,
        dZ*G*Z+Z*dG*Z+Z*G*dZ,dZ*G+Z*dG]
    for x in ds:zero(s.im(tr(x)))
    return {'nonzero_unitary_tangent':dZ != s.zeros(3),
            'isometry_and_projector_tangents_exact':True,
            'all_four_independent_one_loop_trace_variations_real':True,
            'counterterm_identity':
              'Im Tr(M^-1 delta Sigma1 - M^-1 delta M M^-1 Sigma1)=0',
            'scope':'Joint parameter/vertex/propagator CT plus inverse-mass/log-det term; individual CT graphs are not asserted to vanish.'}


def connector_fixture():
    V,Z=fixture(True);D,U,d,v,by=vertices(V)
    _,_,_,_,byc=vertices(s.conjugate(V))
    inv=D.inv();count=0;by_triple={}
    for tri in cubic_species():
        total=0
        for names in sorted(set(itertools.permutations(tri))):
            vs=[by[n] for n in names]; vc=[byc[n] for n in names]
            for use in itertools.product([0,1],repeat=2):
                if (sum(x['type']=='V' for x in vs)+sum(use))%2:continue
                state=1;chis=[]
                for idx,vert in enumerate(vs):
                    chi=state if vert['type']=='S' else 1-state
                    chis.append(chi);state=chi
                    if idx<2 and use[idx]:state=1-state
                assert state==1
                K=vs[2]['chiral'][chis[2]]*inv*vs[0]['chiral'][chis[0]]
                Kc=vc[2]['chiral'][chis[2]]*inv*vc[0]['chiral'][chis[0]]
                for a,b in itertools.product(range(D.rows),repeat=2):
                    value=K[b,a]*vs[1]['chiral'][chis[1]][a,b]
                    conjugate=Kc[b,a]*vc[1]['chiral'][chis[1]][a,b]
                    zero(value-conjugate)
                    total+=1
        by_triple[','.join(tri)]=total;count+=total
    return {'source_of_species':'round009 cubic_species: real Higgs generators and potential',
            'cubic_species_count':len(by_triple),
            'component_checks':count,
            'all_CP_conjugation_differences_exactly_zero':True,
            'symbolic_positive_fermion_masses':True,
            'fixture_has_complex_projector':Z != s.conjugate(Z),
            'checks_by_cubic':by_triple,
            'scope':'Exact finite fixture for the general endpoint-collapse proof. No loop kernel needs equal-mass grouping.'}


def main():
    V,Z=fixture(False)
    cp=s.im(s.conjugate(V[0,0])*V[0,1]*Z[1,0])
    assert cp != 0
    result={'status':'exact ordinary-electroweak closure fixtures',
            'fixture_CP_invariant':str(cp),
            'outer_scalar_collapse':outer_collapse(),
            'nested_symbolic_resolvents':symbolic_resolvents(),
            'one_loop_and_products':one_loop_and_products(),
            'counterterm_tangent':counterterm_tangent(),
            'connectors':connector_fixture(),
            'inherited_crossed_phase_decimal':'-2.01511020238841767020041096575236096564235e-26',
            'crossed_value_recomputed_here':False,
            'direct_GtildeG_matching_completed':False,
            'all_checks_passed':True}
    text=json.dumps(result,indent=2,sort_keys=True)+'\n'
    (HERE/'ew_closure_results.json').write_text(text)
    print(text,end='')


if __name__=='__main__':main()
