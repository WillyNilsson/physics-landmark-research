#!/usr/bin/env python3
"""Exact texture, Ward and chiral-block identities for finite new vectors.

This verifies a p=0 mass-phase cancellation, not direct G-tilde-G matching.
No massless-vector two-loop formula is imported.
"""
from __future__ import annotations

import json
from pathlib import Path
import sympy as s

HERE = Path(__file__).resolve().parent


def zero(A):
    entries = list(A) if isinstance(A, s.MatrixBase) else [A]
    assert all(s.cancel(s.expand(x)) == 0 for x in entries)


def texture():
    m1, m2, d, f, u, F = s.symbols('m1 m2 d f u F', positive=True)
    a, b, t, mv = s.symbols('a b t mv', real=True, nonzero=True)
    M = s.Matrix([[m1,0,0,0,0], [0,m2,0,0,0], [0,0,d,-u,-u],
                  [f,0,0,F,0], [0,f,0,0,F]])
    H = M*M.T
    P = s.diag(0,0,1,0,0)
    PF = s.diag(0,0,0,1,1)
    PQ = s.diag(1,1,0,0,0)
    E = s.zeros(5); E[0,1]=1; E[1,0]=-1
    c = d*d+2*u*u
    Bx = s.zeros(5); Bx[2,2]=d; Bx[3,0]=Bx[4,1]=-f
    Be = s.zeros(5); Be[2,3]=Be[2,4]=-u
    inv = M.inv()
    pxx = ((c+F*F)*H-H*H)/(F*F)-2*d*d*s.eye(5)
    pxe = (H*H-(c+2*F*F)*H)/(F*F)+2*d*d*s.eye(5)
    zero(-Bx*inv*Bx*M.T-P*pxx)
    zero(-(Bx*inv*Be+Be*inv*Bx)*M.T-P*pxe)
    zero(Be*inv*Be)
    # t is the eta-phase coefficient, independent of the X coefficient a.
    CG=s.I*(a*Bx+t*Be)/mv
    zero(CG*inv*CG*M.T-P*(a*a*pxx+a*t*pxe)/(mv*mv))
    QL=s.diag(0,0,a+b,-a,-a)
    QR=s.diag(0,0,b,-a,-a)
    zero(QL*M-M*QR-a*Bx-(2*a+b)*Be)
    Jv=M*QR*inv*QL
    jv= a*a*PF+P*(a*(a+b)*H/(F*F)
          +(b*(a+b)-a*(a+b)*c/(F*F))*s.eye(5))
    zero(Jv-jv)
    for X in [P*E, P*H*E, E*P, Jv*E, E*Jv, PQ*QL, PQ*CG]: zero(X)
    # Inner-Goldstone scalar Frechet identities need degree <=2; inner-W
    # and outer-vector identities need only the support relations above.
    r0,r1,r2=s.symbols('r0 r1 r2',real=True)
    zero(P*(r1*E+r2*(H*E+E*H)))
    # Ordinary neutral Z nested class, separately scoped from crossed graphs.
    q=s.symbols('q',real=True)
    Jz=q*(q*s.eye(5)-PQ/2)
    zero(Jz-Jz.T)
    zero(Jz*E-q*(q-s.Rational(1,2))*E)
    # The old charged-SM gauging is not substituted into this result.
    return {'arbitrary_nonzero_mass_parameters':True,
            'Goldstone_X_square_polynomial_coefficients_H2_H_I':
                ['-1/F^2','(c+F^2)/F^2','-2 d^2'],
            'Goldstone_cross_polynomial_coefficients_H2_H_I':
                ['1/F^2','-(c+2 F^2)/F^2','2 d^2'],
            'arbitrary_eaten_direction_projector_polynomial':True,
            'Ward_charge_mismatch_exact':True,
            'new_vector_J_decomposition_exact':True,
            'PE_PHE_EP_JvE_EJv_all_zero':True,
            'new_one_loop_correction_has_zero_Q_rows':True,
            'neutral_Z_nested_conditions_exact':True}


def chiral_blocks():
    # After the inner integration, Lorentz covariance leaves slash(k) and
    # scalar chiral blocks. Work in a timelike frame to suppress the trivial
    # 2x2 spin identity; matrix D and charged bilinear Q do NOT commute.
    D,Q=s.symbols('D Q',commutative=False)
    k,mu,B,B1=s.symbols('k mu B B1',commutative=True)
    S=s.Matrix([[D,k],[k,D]])
    SigmaG=s.Matrix([[mu**2*B*D*Q,-k*B1*D*Q*D],
                     [-k*mu**2*B1*Q,mu**2*B*Q*D]])
    T=S*SigmaG*S
    expect_LL=(mu**2*B*(D**2*Q+k*k*Q)
               -k*k*B1*(D**2*Q+mu**2*Q))*D
    expect_RR=D*(mu**2*B*(Q*D**2+k*k*Q)
                 -k*k*B1*(Q*D**2+mu**2*Q))
    assert s.expand(T[0,0]-expect_LL)==0
    assert s.expand(T[1,1]-expect_RR)==0
    # A pure-left charged vector yields no chirality-flip inner block.
    SigmaW=s.Matrix([[0,0],[k*Q,0]])
    TW=S*SigmaW*S
    assert s.expand(TW[0,0]-k*k*Q*D)==0
    assert s.expand(TW[1,1]-k*k*D*Q)==0
    # Explicit Clifford contraction checks the outer numerator reduction.
    i=s.I; o=s.zeros(2); one=s.eye(2)
    pauli=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-i],[i,0]]),s.diag(1,-1)]
    gamma=[s.BlockMatrix([[o,one],[one,o]]).as_explicit()]
    gamma += [s.BlockMatrix([[o,x],[-x,o]]).as_explicit() for x in pauli]
    PL=s.diag(1,1,0,0);PR=s.eye(4)-PL
    l,r,x,y=s.symbols('l r x y',real=True)
    vertex=[g*(l*PL+r*PR) for g in gamma]
    Tdiag=x*PL+y*PR
    metric=[1,-1,-1,-1]
    contracted=sum((metric[j]*vertex[j]*Tdiag*vertex[j] for j in range(4)),s.zeros(4))
    zero(contracted-4*l*r*(y*PL+x*PR))
    longitudinal=k*k*vertex[0]*Tdiag*vertex[0]
    zero(longitudinal-k*k*l*r*(y*PL+x*PR))
    return {'noncommuting_inner_charged_scalar_blocks_exact':True,
            'noncommuting_inner_charged_W_blocks_exact':True,
            'outer_vector_transverse_Clifford_factor_in_4d':4,
            'outer_vector_longitudinal_Clifford_factor':'k^2',
            'dimensional_continuation_note':'The transverse scalar factor is D in D dimensions; it multiplies an identically zero flavor trace. No evanescent gamma structure is discarded.',
            'mass_phase_flavor_traces':['Tr[Jv R E R]','Tr[Jv R H E R]',
                                      'Tr[JC R E R]','Tr[H JC R E R]']}


def topology():
    # N is a neutral new-sector endpoint, C is a charged weak/Higgs endpoint.
    # The original up block is annihilated by both new vector and Goldstone.
    patterns=['NCCN','CNNC','NCNC','CNCN']
    allowed={}
    for start in ['down','up']:
        for word in patterns:
            state=start;ok=True
            for x in word:
                if x=='C':state='up' if state=='down' else 'down'
                elif state=='up':ok=False
            allowed[start+':'+word]=ok
    assert allowed['down:NCCN']
    assert allowed['up:CNNC']
    assert all(not val for key,val in allowed.items() if key.endswith(('NCNC','CNCN')))
    return {'two_chord_endpoint_words':allowed,
            'crossed_new_neutral_charged_words_absent':True,
            'remaining_reverse_nesting':'External up inverse mass removes the external up Yukawa; summing up flavors produces real V^dagger V=Z. Pure-left outer W has no p=0 chirality-flip block.',
            'bosonic_connectors':'No tree new-vector/Higgs or mixed new-vector/W vertex when leading Y/new kinetic mixing and H-singlet portals vanish.'}


def main():
    result={'status':'Exact finite-new-multiplet nested mass-phase identities',
            'texture':texture(),'chiral_blocks':chiral_blocks(),'topology':topology(),
            'scope':'Aligned neutral-SM embedding; zero external momentum; zero leading Y/new kinetic mixing and H-singlet portals. Exact heavy masses, finite vector masses and arbitrary covariant-gauge scalar kernels. This is not a direct topological matching or full strong-angle calculation.',
            'verification_kind':'Symbolic arbitrary-parameter matrix identities and noncommuting chiral algebra; finite graph-word enumeration',
            'all_checks_passed':True}
    (HERE/'finite_gauge_identity_results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
