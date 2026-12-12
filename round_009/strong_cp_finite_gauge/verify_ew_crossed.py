#!/usr/bin/env python3
"""Finite crossed SM-boson mass-phase contribution, with explicit scope.

Verifies the D-dimensional numerator, UV/evanescent coefficients, physical
vector Wick sign, scalar-source normalization, precision and symmetries.
It does not calculate the direct topological matching coefficient.
"""
from __future__ import annotations

import itertools,json
from pathlib import Path
import mpmath as mp
from explore_ew_crossed import (crossed_coefficients,integrated_crossed,
    pole_coefficient_groups,dimensional_spin_polynomials,spin_polynomials,
    connector_flavor_audit)
from verify_gaugeless_mass_phase import strings

HERE=Path(__file__).resolve().parent


def physical(raw):
    # Each vector propagator is -i g_munu/(k²-mV²), versus +i for a scalar.
    # Vertex i factors and the two Wick measures are otherwise common.
    return mp.fsum(((-1)**t.count('V'))*v for t,v in raw['raw_parts'].items())


def direct_spinor_test():
    mp.mp.dps=85
    one=mp.eye(2);zero=mp.matrix(2,2);I=mp.j
    pauli=[mp.matrix([[0,1],[1,0]]),mp.matrix([[0,-I],[I,0]]),mp.diag([1,-1])]
    def blocks(a,b,c,d):
        z=mp.matrix(a.rows+c.rows,a.cols+b.cols)
        z[:a.rows,:a.cols]=a;z[:a.rows,a.cols:]=b
        z[a.rows:,:a.cols]=c;z[a.rows:,a.cols:]=d
        return z
    gamma=[blocks(zero,one,one,zero)]+[I*blocks(zero,x,-x,zero) for x in pauli]
    PL=mp.diag([1,1,0,0]);PR=mp.eye(4)-PL
    def kron(A,B):return mp.matrix([[A[i//B.rows,j//B.cols]*B[i%B.rows,j%B.cols]
                                    for j in range(A.cols*B.cols)] for i in range(A.rows*B.rows)])
    masses=[mp.mpf(2),mp.mpf(5)];D=mp.diag(masses);Di=mp.diag([1/x for x in masses])
    C=mp.matrix([[1+I,2-3*I],[4+2*I,-1+I]])/7
    C2=mp.matrix([[2-I,1+2*I],[-3+I,4+I]])/9
    L=mp.matrix([[1,2+I],[2-I,-1]])/5
    R=mp.matrix([[3,1-2*I],[1+2*I,2]])/8
    L2=mp.matrix([[2,1+3*I],[1-3*I,4]])/11
    R2=mp.matrix([[1,2-I],[2+I,-2]])/13
    k=[mp.mpf('.9'),mp.mpf('1.3'),0,0]
    l=[mp.mpf('1.1'),mp.mpf('-.7'),mp.mpf('.3'),0]
    dots=lambda a,b:mp.fsum(x*y for x,y in zip(a,b))
    mom=[k,[x+y for x,y in zip(k,l)],l]
    props=[];rp=[]
    for q in mom:
        sq=dots(q,q);r=mp.diag([1/(sq+x*x) for x in masses])
        slash=sum((q[i]*gamma[i] for i in range(4)),mp.matrix(4,4))
        props.append(kron(mp.eye(4),D*r)-I*kron(slash,r))
        rp.append([D*r,r])
    errors={}
    for typ in ['SS','SV','VS','VV']:
        A=[C.H,C] if typ[0]=='S' else [L,R]
        B=[C2.H,C2] if typ[1]=='S' else [L2,R2]
        def vertex(kind,vals,pol):
            base=kron(PL,vals[0])+kron(PR,vals[1])
            return base if kind=='S' else kron(gamma[pol],one)*base
        direct=mp.matrix(8,8)
        for a,b in itertools.product(range(4) if typ[0]=='V' else [0],range(4) if typ[1]=='V' else [0]):
            ga=vertex(typ[0],A,a);gb=vertex(typ[1],B,b)
            direct+=ga*props[0]*gb*props[1]*ga*props[2]*gb
        projected=kron(PR,Di)*direct
        direct=mp.fsum(projected[i,i] for i in range(8))/2
        reduced=mp.mpc(0)
        for use in [(0,0,0),(1,1,0),(1,0,1),(0,1,1)]:
            data=spin_polynomials()[typ,use];ch=data['chirality'];pol=data['polynomial']
            weight=sum(mp.mpf(str(a))*b for a,b in zip(pol,[1,dots(k,k),dots(l,l),dots(k,l)]))
            T=Di*A[ch[0]]*rp[0][use[0]]*B[ch[1]]*rp[1][use[1]]*A[ch[2]]*rp[2][use[2]]*B[ch[3]]
            reduced+=weight*mp.fsum(T[i,i] for i in range(2))
        errors[typ]=abs(direct-reduced)
    assert max(errors.values())<mp.mpf('1e-75')
    return errors


def main():
    spin=direct_spinor_test()
    # The exact scalar-source result fixes the common mass-phase convention.
    baseline=integrated_crossed(crossed_coefficients(85,True,False))
    expected=mp.mpf('6.216591435808559953007528388881356707283217246689707e-27')
    assert abs(baseline['raw_parts']['SS']-expected)<mp.mpf('1e-65')
    precision={};coeff=None
    for dps in [65,85,110]:
        co=crossed_coefficients(dps)
        raw=integrated_crossed(co)
        precision[str(dps)]={'raw_numerator_sectors':raw,'crossed_mass_phase':physical(raw)}
        if dps==85:coeff=co
    ref=precision['110']['crossed_mass_phase']
    assert abs(precision['65']['crossed_mass_phase']-ref)<mp.mpf('1e-52')
    assert abs(precision['85']['crossed_mass_phase']-ref)<mp.mpf('1e-70')
    symmetry={}
    for variant in ['conjugate','rephased','real','unitary','degenerate_up']:
        val=physical(integrated_crossed(crossed_coefficients(85,variant=variant)))
        symmetry[variant]=val
        target=-ref if variant=='conjugate' else ref if variant=='rephased' else mp.mpf(0)
        assert abs(val-target)<mp.mpf('1e-65'),variant
    mp.mp.dps=85
    scales={}
    for mu in ['1000','100000','1000000']:
        val=physical(integrated_crossed(coeff,mu))
        scales[mu]=val
        assert abs(val-ref)<mp.mpf('1e-65')
    poles={}
    for order in range(3):
        groups=pole_coefficient_groups(crossed_coefficients(85,dimensional_order=order))
        maximum=max(abs(v) for v in groups.values())
        assert maximum<mp.mpf('1e-70')
        poles[str(order)]={'independent_groups':len(groups),'maximum_CP_residual':maximum}
    connectors=connector_flavor_audit(85)
    assert max(connectors['maximum_CP_conjugation_difference_by_cubic'].values())<mp.mpf('1e-70')
    spins={str(k):{'chirality':v['chirality'],'polynomial_1_p2_q2_pdotq':[str(x) for x in v['polynomial']]}
           for k,v in dimensional_spin_polynomials().items()}
    out={'status':'Finite crossed SM-boson mass-phase contribution in Feynman gauge; direct theta excluded',
         'physical_crossed_mass_phase':ref,
         'direct_full_spinor_vs_reduced_polynomial_errors':spin,
         'scalar_only_gaugeless_source_normalization':baseline,
         'dimensional_Clifford_polynomials':spins,
         'UV_and_evanescent_groups_by_power_of_D_minus_4':poles,
         'precision_scan':precision,'symmetry_checks':symmetry,'subtraction_scale_GeV':scales,
         'cubic_connector_flavor_audit':connectors,
         'vector_propagator_relative_sign_by_sector':{'SS':1,'SV':-1,'VS':-1,'VV':1},
         'scope':'Zero external momentum, xi_W=xi_Z=xi_photon=1, tree EW masses and literal benchmark fermion inputs. This value is the crossed one-open-fermion-line topology contribution after the explicitly checked CP-odd pole cancellations. It is not a direct topological matching coefficient or a total physical theta. Other mass-phase topology closure is discussed separately and is not inferred from this number.',
         'exact_vs_numerical':'The D-dimensional Clifford trace is exact. General UV reality is proved by projector/Hermiticity algebra in the note, supplemented by an exact nonzero-CP isometry fixture and actual-benchmark high-precision group checks. Integral evaluation and precision/symmetry tests are numerical.',
         'all_checks_passed':True}
    (HERE/'ew_crossed_results.json').write_text(json.dumps(strings(out),indent=2)+'\n')
    print(json.dumps(strings(out),indent=2))


if __name__=='__main__':main()
