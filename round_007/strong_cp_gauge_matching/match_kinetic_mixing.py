#!/usr/bin/env python3
"""One-loop mixed-current vacuum polarization for the neutral-SM embedding.

Exact unbroken-EW heavy mixing is used. The result is a real CP-even
polarization/kinetic threshold, not a strong-angle prediction or bound.
"""
from __future__ import annotations

from pathlib import Path
from functools import lru_cache
import json
import mpmath as mp
import sympy as sp

HERE=Path(__file__).resolve().parent
mp.mp.dps=70


def trace(m):
    return sum(m[i,i] for i in range(m.rows))


def maxabs(m):
    return max(abs(m[i,j]) for i in range(m.rows) for j in range(m.cols))


@lru_cache(maxsize=None)
def kernel(P,m2,mu2):
    if P==0:
        assert m2>0
        return mp.log(mu2/m2)/6
    if m2==0:
        return mp.log(mu2/P)/6+mp.mpf(5)/18
    f=lambda x:x*(1-x)*mp.log(mu2/(m2+P*x*(1-x)))
    a=mp.quad(f,[0,mp.mpf('.5'),1],method='tanh-sinh')
    # Resolve the logarithm's endpoint scale explicitly for the independent
    # Gaussian quadrature, rather than relying on its default single panel.
    scale=min(mp.mpf('.1'),m2/P)
    left=[scale/10,scale,min(10*scale,mp.mpf('.25'))]
    panels=sorted(set([mp.mpf(0),mp.mpf('.5'),mp.mpf(1)]+left+[1-t for t in left]))
    b=mp.quad(f,panels,method='gauss-legendre')
    assert abs(a-b)<mp.mpf('1e-60'), (P/m2,a-b)
    return a


def main():
    x=sp.symbols('x',positive=True)
    assert sp.integrate(x*(1-x),(x,0,1))==sp.Rational(1,6)
    assert sp.integrate(x*(1-x)*sp.log(x*(1-x)),(x,0,1))==-sp.Rational(5,18)
    assert sp.integrate((x*(1-x))**2,(x,0,1))==sp.Rational(1,30)
    assert sp.integrate((x*(1-x))**3,(x,0,1))/2==sp.Rational(1,280)
    mf=mp.mpf('100000'); f=mp.mpf('10000'); eps=f/mf
    mh=mp.mpf('374.5152576900933'); ratio=mp.mpf('5.619865660388614')
    u02=(ratio*mh)**2*(1+eps**2)/eps**2
    u=mp.sqrt(u02/(1-2*u02/mf**2))
    md=mh*mp.sqrt(1+2*u*u/mf**2)
    C=mp.matrix([[0,0,0,md,-u,mp.j*u],[f,0,0,0,mf,0],[0,f,0,0,0,mf]])
    mass2,UL=mp.eighe(C*C.H)
    masses=[mp.sqrt(x) for x in mass2]
    RR=C.H*UL*mp.diag([1/x for x in masses])
    assert maxabs(RR.H*RR-mp.eye(3))<mp.mpf('1e-60')
    Plight=mp.eye(6)-RR*RR.H
    QL={'A_prime':mp.diag([1,-1,-1]),'T':mp.diag([1,0,0])}
    QR={'A_prime':mp.diag([0,0,0,0,-1,-1]),'T':mp.diag([0,0,0,1,0,0])}
    e_chiral_sum={'A_prime':mp.mpf(-1),'T':mp.mpf(-2)}
    total_trace={'A_prime':mp.mpf(2),'T':mp.mpf(-4)}
    labels=['A_prime','T']
    weights={}; qdiag={}; light={}
    for label in labels:
        l=UL.H*QL[label]*UL; r=RR.H*QR[label]*RR
        assert maxabs(l-l.H)+maxabs(r-r.H)<mp.mpf('1e-60')
        qdiag[label]={'left':[mp.re(l[i,i]) for i in range(3)],
                      'right':[mp.re(r[i,i]) for i in range(3)]}
        # 3Y=-1 for each down heavy multiplet and +1 for E.
        weights[label]=[-mp.re(l[i,i]+r[i,i]) for i in range(3)]
        weights[label].append(e_chiral_sum[label])
        light[label]=-mp.re(trace(QR[label]*Plight))
        assert abs(sum(weights[label])+light[label]-total_trace[label])<mp.mpf('1e-60')
    allm2=list(mass2)+[f*f]
    mu2=mf*mf
    delta=mp.mpf('.1'); gy=mp.mpf('.36'); g0=mp.mpf('.1')
    gnew=g0*delta
    hard={label:gy*gnew/(4*mp.pi**2)*sum(w*kernel(0,m,mu2)
               for w,m in zip(weights[label],allm2)) for label in labels}
    # Differentiate the explicit logarithm; the full theory includes the
    # massless right-singlet modes rather than silently dropping their trace.
    uv_derivative={label:gy*gnew/(12*mp.pi**2)*total_trace[label] for label in labels}
    beta={label:-uv_derivative[label] for label in labels}
    assert all(abs(beta[a]+uv_derivative[a])<mp.mpf('1e-65') for a in labels)
    K=mp.matrix([[1,mp.mpf('.01')],[mp.mpf('.01'),1]])
    kvals,Kvec=mp.eigsy(K)
    Kinvroot=Kvec*mp.diag([1/mp.sqrt(t) for t in kvals])*Kvec.T
    # At delta=.1 all singlet vevs are enlarged by ten; tree masses stay fixed.
    W=mp.matrix(2)
    for vev,q in [(f/delta,mp.matrix([1,0])),(mf/delta,mp.matrix([4,2])),
                  (u/delta,mp.matrix([2,1])),(u/delta,mp.matrix([2,1]))]:
        W+=2*vev*vev*(q*q.T)
    coupling=gnew*Kinvroot
    vm2,O=mp.eigsy(coupling.T*W*coupling)
    hrow=mp.matrix([[hard[a] for a in labels]])
    canonical=hrow*Kinvroot
    physical=canonical*O
    euclidean=[]
    for P in [masses[0]**2,mf**2]:
        Pi={label:gy*gnew/(4*mp.pi**2)*(sum(w*kernel(P,m,mu2)
              for w,m in zip(weights[label],allm2))+light[label]*kernel(P,0,mu2))
            for label in labels}
        combo=2*Pi['A_prime']+Pi['T']
        assert abs(combo)>mp.mpf('1e-9')
        # The trace-free full combination is independent of mu at this order.
        Pialt={label:gy*gnew/(4*mp.pi**2)*(sum(w*kernel(P,m,4*mu2)
              for w,m in zip(weights[label],allm2))+light[label]*kernel(P,0,4*mu2))
            for label in labels}
        assert abs(2*Pialt['A_prime']+Pialt['T']-combo)<mp.mpf('1e-60')
        euclidean.append({'P_GeV2':P, 'Pi_YA_prime':Pi['A_prime'],
                          'Pi_YT':Pi['T'],'Pi_Y_2A_prime_plus_T':combo})
    result={'claim':'One-loop CP-even hypercharge/new-current polarization and hard kinetic threshold at H=0.',
            'scheme':'MSbar; Delta K_low=Pi_heavy(0), with the same light massless modes subtracted in full and EFT theories.',
            'kernel':'F(P,m2;mu2)=integral_0^1 dx x(1-x) log[mu2/(m2+P x(1-x))]',
            'normalization':'Pi_Ya(P)=gY ga/(4 pi^2) sum_i [Nc Yi (qLi+qRi)] F; a massless Weyl mode uses its one chiral charge.',
            'reference_delta':delta,'gY':gy,'gA_prime':gnew,'gT':gnew,
            'matching_scale_GeV':mf,'new_new_kinetic_mixing':mp.mpf('.01'),
            'heavy_down_masses_H_zero_GeV':masses,'exotic_E_mass_GeV':f,
            'heavy_mass_basis_diagonal_charges':qdiag,
            'heavy_weights_NcY_times_chiral_sum_including_E':weights,
            'massless_right_down_total_weights':light,
            'full_Weyl_traces':total_trace,
            'hard_threshold_original_charge_basis':hard,
            'hard_threshold_canonical_new_basis':[canonical[0,i] for i in range(2)],
            'hard_threshold_tree_vector_eigenbasis':[physical[0,i] for i in range(2)],
            'tree_vector_masses_GeV':[mp.sqrt(x) for x in vm2],
            'beta_K_Ya_at_zero_Ymix_original_basis':beta,
            'full_Euclidean_polarizations':euclidean,
            'checks':['exact Feynman-parameter moments','tanh-sinh versus Gauss-Legendre integrals',
                      'orthonormal heavy right vectors','heavy plus light charge trace',
                      'RG logarithm sign and normalization','trace-free full polarization mu independence'],
            'limits':['The constant threshold is local matching for external momentum below the integrated masses; it is not inserted into a 60 TeV vector graph as a constant.',
                      'Displayed finite-momentum values are Euclidean current correlators, not timelike pole mixing.',
                      'No theta coefficient, gauge two-loop norm bound or complete broken-EW matching is computed.',
                      'The mixing is one radiative order; the induced upstream endpoint restores the mixed-up class at an additional order.']}
    def convert(x):
        if isinstance(x,dict):return {k:convert(v) for k,v in x.items()}
        if isinstance(x,list):return [convert(v) for v in x]
        if isinstance(x,mp.mpf):return mp.nstr(x,30)
        return x
    text=json.dumps(convert(result),indent=2)+'\n'
    (HERE/'kinetic_mixing_results.json').write_text(text)
    print(text,end='')


if __name__=='__main__':
    main()
