#!/usr/bin/env python3
"""Complete constant-field fg numerator for one scalar crossed graph.

F12=f,F34=g isolates the parity-odd G.Gdual structure. Spin, covariant
endpoint and closed-loop phase terms are all retained before an exact
Gaussian coordinate average. This is an integrand certificate, NOT a
finite three-loop matching bound: forest subtractions remain open.
"""
from __future__ import annotations

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
import itertools
import json
from pathlib import Path

import sympy as s
from verify_ew_closure import fixture,vertices,zero

HERE=Path(__file__).resolve().parent


def rat(x):
    x=s.Rational(x)
    return Q(int(x.p),int(x.q))


def cmul(a,b):
    return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])


def clifford(a,b):
    inversions=sum(1 for i in range(4) for j in range(4)
                   if (a>>i)&1 and (b>>j)&1 and i>j)
    return (-1 if inversions%2 else 1),a^b


@lru_cache(None)
def word(masks):
    sign=1;mask=0
    parity=[]
    for m in masks:
        parity.append(m.bit_count()%2)
        ss,mask=clifford(mask,m);sign*=ss
    if mask not in [0,15]:return ()
    out=[]
    for start in [-1,1]:
        chi=start;bits=0
        for j,odd in enumerate(parity):
            if chi==1:bits|=1<<j
            if odd:chi=-chi
        assert chi==start
        out.append((bits,2*sign*(start if mask==15 else 1)))
    return tuple(out)


def gaussian_data(times):
    t=list(map(s.Rational,times));L=s.zeros(3)
    # Fermion cycle 12,23,34,41; boson chords13,24; vertex4 fixed at0.
    edges=[(0,1),(1,2),(2,3),(3,0),(0,2),(1,3)]
    for tau,(a,b) in zip(t,edges):
        v=s.zeros(3,1)
        if a<3:v[a]+=1
        if b<3:v[b]-=1
        L+=v*v.T/tau
    R=s.Matrix([[1,-1,0],[0,1,-1],[0,0,1],[-1,0,0]])
    forms=R.col_join(s.eye(3))
    covariance=forms*(2*L.inv())*forms.T
    cov=[[rat(covariance[i,j]) for j in range(7)] for i in range(7)]
    @lru_cache(None)
    def moment(labels):
        if not labels:return Q(1)
        if any(sum(x%4==j for x in labels)%2 for j in range(4)):return Q(0)
        a=labels[0];ans=Q(0)
        for k in range(1,len(labels)):
            b=labels[k]
            if a%4==b%4:
                ans+=cov[a//4][b//4]*moment(labels[1:k]+labels[k+1:])
        return ans
    U=s.factor(L.det()*s.prod(t))
    return L,U,moment


def segment(j,tau,f,g):
    # Each term: real coefficient after factoring i^(f+g), Clifford mask,
    # Gaussian linear label or None, mass-subset bit, endpoint count.
    tau=Q(tau)
    base=[(Q(1),0,None,1<<j,0)]
    base += [(1/(2*tau),1<<mu,4*j+mu,0,0) for mu in range(4)]
    def multiply_spin(terms,mask,factor):
        ans=[]
        for co,m,v,mb,ep in terms:
            sign,new=clifford(m,mask)
            ans.append((co*factor*sign,new,v,mb,ep))
        return ans
    endpoint_f=[(Q(1,2),1,4*j+1,0,1),(-Q(1,2),2,4*j,0,1)]
    endpoint_g=[(Q(1,2),4,4*j+3,0,1),(-Q(1,2),8,4*j+2,0,1)]
    if (f,g)==(0,0):return base
    if (f,g)==(1,0):return multiply_spin(base,3,tau)+endpoint_f
    if (f,g)==(0,1):return multiply_spin(base,12,tau)+endpoint_g
    return (multiply_spin(base,15,tau*tau)
            +multiply_spin(endpoint_f,12,tau)
            +multiply_spin(endpoint_g,3,tau))


def phase_terms(f,g):
    def area(a,b):
        # Omega = x1.F.x2 + x2.F.x3, since x4=0.
        return [(Q(1,2),(16+a,20+b)),(-Q(1,2),(16+b,20+a)),
                (Q(1,2),(20+a,24+b)),(-Q(1,2),(20+b,24+a))]
    if (f,g)==(0,0):return [(Q(1),())]
    if (f,g)==(1,0):return area(0,1)
    if (f,g)==(0,1):return area(2,3)
    return [(x*y,tuple(sorted(v+w))) for x,v in area(0,1) for y,w in area(2,3)]


def coefficients(times):
    L,U,moment=gaussian_data(times)
    result=defaultdict(Q);terms=0
    # Each source goes either to the loop phase(-1) or to a segment0..3.
    for lf,lg in itertools.product(range(-1,4),repeat=2):
        phase_degree=(int(lf==-1),int(lg==-1))
        options=[segment(j,times[j],int(lf==j),int(lg==j)) for j in range(4)]
        for pick in itertools.product(*options):
            spin=word(tuple(x[1] for x in pick))
            if not spin:continue
            pref=-Q(1)  # all terms have exactly i^2
            labels=[];mass=0;endpoint=0
            for co,mask,var,mb,ep in pick:
                pref*=co;mass|=mb;endpoint+=ep
                if var is not None:labels.append(var)
            phase_count=sum(phase_degree)
            category=('phase_quadratic' if phase_count==2 else
                      'phase_linear' if phase_count==1 else
                      'endpoint_no_phase' if endpoint else 'spin_only')
            for pc,pv in phase_terms(*phase_degree):
                average=moment(tuple(sorted(labels+list(pv))))
                if not average:continue
                terms+=1
                for bits,trace in spin:
                    result[bits,mass,category]+=pref*pc*average*trace
    result={k:v for k,v in result.items() if v}
    return result,L,U,terms


def contraction(co,common_exponent=False,massless_numerator=False,
                exponent_weights=(1,2,3,4)):
    V,Z=fixture();D,U,d,vev,vs=vertices(V)
    ms=list(map(Q,[2,3,5,7,11]));rep=dict(zip(D.diagonal(),map(s.Integer,ms)))
    rep[vev]=s.Integer(20)
    names=['h','G1','h','G1'];mat=[]
    for name in names:
        pair=[]
        for chir in [1,0]:  # gamma1234=-1 -> PR/C; +1 -> PL/C^dagger
            M=vs[name]['chiral'][chir].subs(rep).applyfunc(s.expand)
            pair.append([[(rat(s.re(M[i,j])),rat(s.im(M[i,j])))
                          for j in range(5)] for i in range(5)])
        mat.append(pair)
    out=defaultdict(Q);paths=0
    for ids in itertools.product(range(5),repeat=4):
        masses=[ms[ids[(j+1)%4]] for j in range(4)]
        exponent=Q(0) if common_exponent else sum(Q(exponent_weights[j])*m*m for j,m in enumerate(masses))
        active=False
        for (bits,mass,category),coef in co.items():
            if massless_numerator and mass:continue
            val=(Q(1),Q(0))
            for j in range(4):
                val=cmul(val,mat[j][(bits>>j)&1][ids[j]][ids[(j+1)%4]])
            if not val[1]:continue
            active=True
            for j in range(4):
                if (mass>>j)&1:coef*=masses[j]
            out[category,exponent]+=coef*val[1]
        paths+=int(active)
    return {k:v for k,v in out.items() if v},paths


def vertex_corner():
    # Exact Laurent residue as (t1,t2,a)=rho*(1,2,5), with(t3,t4,b)=(3,4,7).
    # The largest explicit inverse power is rho^-2, so the Gaussian
    # covariance through first order gives the entire rho^-1 numerator.
    rho=s.symbols('rho',positive=True)
    ts=[rho,2*rho,s.Integer(3),s.Integer(4),5*rho,s.Integer(7)]
    Lap=s.Matrix([[1/ts[0]+1/ts[3]+1/ts[4],-1/ts[0],-1/ts[4]],
                  [-1/ts[0],1/ts[0]+1/ts[1]+1/ts[5],-1/ts[1]],
                  [-1/ts[4],-1/ts[1],1/ts[1]+1/ts[2]+1/ts[4]]])
    forms=s.Matrix([[1,-1,0],[0,1,-1],[0,0,1],[-1,0,0]]).col_join(s.eye(3))
    Cov=(forms*(2*Lap.inv())*forms.T).applyfunc(s.cancel)
    C0=[[rat(s.limit(Cov[i,j],rho,0)) for j in range(7)] for i in range(7)]
    C1=[[rat(s.limit(s.diff(Cov[i,j],rho),rho,0)) for j in range(7)] for i in range(7)]
    # Both short edge displacements vanish at zeroth order. This removes
    # the only candidate rho^-2 numerator and proves first-order covariance
    # data suffice for the complete rho^-1 residue.
    assert all(C0[i][j]==0 for i in [0,1] for j in range(7))
    @lru_cache(None)
    def moment(labels):
        if not labels:return Q(1),Q(0)
        if any(sum(x%4==j for x in labels)%2 for j in range(4)):
            return Q(0),Q(0)
        a=labels[0];v0=Q(0);v1=Q(0)
        for k in range(1,len(labels)):
            b=labels[k]
            if a%4!=b%4:continue
            m0,m1=moment(labels[1:k]+labels[k+1:])
            c0=C0[a//4][b//4];c1=C1[a//4][b//4]
            v0+=c0*m0;v1+=c1*m0+c0*m1
        return v0,v1
    def segment_scaled(j,tau,f,g):
        hard=int(j<2)
        # Add the exact explicit rho power to each numerator term.
        base=[(Q(1),0,None,1<<j,0,0)]
        base += [(1/(2*Q(tau)),1<<mu,4*j+mu,0,0,-hard) for mu in range(4)]
        def spin(terms,mask,factor,power):
            out=[]
            for co,m,v,mb,ep,p in terms:
                sign,new=clifford(m,mask)
                out.append((co*factor*sign,new,v,mb,ep,p+power))
            return out
        ef=[(Q(1,2),1,4*j+1,0,1,0),(-Q(1,2),2,4*j,0,1,0)]
        eg=[(Q(1,2),4,4*j+3,0,1,0),(-Q(1,2),8,4*j+2,0,1,0)]
        if (f,g)==(0,0):return base
        if (f,g)==(1,0):return spin(base,3,Q(tau),hard)+ef
        if (f,g)==(0,1):return spin(base,12,Q(tau),hard)+eg
        return spin(base,15,Q(tau)**2,2*hard)+spin(ef,12,Q(tau),hard)+spin(eg,3,Q(tau),hard)
    residues=defaultdict(Q)
    for lf,lg in itertools.product(range(-1,4),repeat=2):
        phase_degree=(int(lf==-1),int(lg==-1))
        options=[segment_scaled(j,j+1,int(lf==j),int(lg==j)) for j in range(4)]
        for pick in itertools.product(*options):
            spin=word(tuple(x[1] for x in pick))
            if not spin:continue
            power=sum(x[5] for x in pick);needed=-1-power
            if needed not in [0,1]:continue
            pref=-Q(1);labels=[];mass=0;endpoint=0
            for co,mask,var,mb,ep,p in pick:
                pref*=co;mass|=mb;endpoint+=ep
                if var is not None:labels.append(var)
            nphase=sum(phase_degree)
            cat=('phase_quadratic' if nphase==2 else 'phase_linear' if nphase==1 else
                 'endpoint_no_phase' if endpoint else 'spin_only')
            for pc,pv in phase_terms(*phase_degree):
                average=moment(tuple(sorted(labels+list(pv))))[needed]
                for bits,trace in spin:
                    residues[bits,mass,cat]+=pref*pc*average*trace
    residues={k:v for k,v in residues.items() if v}
    vals,_=contraction(residues,exponent_weights=(0,0,3,4))
    # U=rho*u1+O(rho^2); the radial measure is rho^2 d rho.
    U=s.cancel(Lap.det()*s.prod(ts));u1=rat(s.limit(U/rho,rho,0))
    full=defaultdict(Q)
    for (cat,ex),v in vals.items():full[ex]+=v/(u1*u1)
    full={k:v for k,v in full.items() if v}
    assert full
    first=min(full);leading=full[first]
    tail=sum(abs(v)*Q(1,2)**int(k-first) for k,v in full.items() if k>first)
    # e>2 gives a rational positive certificate, without assuming the
    # exponentials at unequal integer arguments can accidentally cancel.
    assert leading>0 and tail<leading/2
    return {'scaling':{'t1':'rho','t2':'2 rho','a':'5 rho','t3':'3','t4':'4','b':'7'},
            'U_over_rho_limit':str(u1),
            'radial_log_residue_CP_odd_exponential_coefficients':{str(k):str(v) for k,v in sorted(full.items())},
            'boson_exponential_common_factor':'exp(-7 m_G^2)',
            'definition':'lim(rho^3 * CP_odd_Gaussian_numerator/U^2), before common (4pi)^-6, charge and graph factors',
            'exact_series_order_sufficient':True,
            'no_rho_minus2_numerator':True,
            'positive_residue_certificate':{'lowest_exponent':str(first),
                'lower_coefficient_after_factoring_lowest_exponential':str(leading/2),
                'proof':'The absolute remaining tail bounded using e>2 is smaller than half the leading positive coefficient.'},
            'nonzero_logarithmic_vertex_corner':True,
            'conclusion':'Standalone bare h-G1 crossed CP kernel has no finite absolute integral. Local Yukawa vertex forest subtraction or demonstrated cancellation in a complete graph sum is necessary; no divergent physical matching coefficient is claimed.'}


def clifford_check():
    I=s.I;o=s.zeros(2);one=s.eye(2)
    sigma=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-I],[I,0]]),s.diag(1,-1)]
    gamma=[s.BlockMatrix([[o,one],[one,o]]).as_explicit()]
    gamma += [I*s.BlockMatrix([[o,x],[-x,o]]).as_explicit() for x in sigma]
    basis=[]
    for mask in range(16):
        M=s.eye(4)
        for j in range(4):
            if (mask>>j)&1:M=M*gamma[j]
        basis.append(M)
    for a,b in itertools.product(range(16),repeat=2):
        sign,mask=clifford(a,b);zero(basis[a]*basis[b]-sign*basis[mask])
    zero(basis[15]-s.diag(1,1,-1,-1))


def main():
    clifford_check()
    # Unequal rational proper times; contraction exponent uses1,2,3,4.
    times=[Q(1),Q(2),Q(3),Q(4),Q(5),Q(7)]
    co,L,U,terms=coefficients(times)
    values,paths=contraction(co)
    leading,_=contraction(co,common_exponent=True,massless_numerator=True)
    # The complete leading global-UV flavor sum vanishes at this fixture.
    assert not leading
    full=defaultdict(Q);spin=defaultdict(Q)
    for (cat,ex),v in values.items():
        full[ex]+=v
        if cat=='spin_only':spin[ex]+=v
    full={k:v for k,v in full.items() if v};spin={k:v for k,v in spin.items() if v}
    assert full
    assert full!=spin
    # Derive the graph determinant and its four overlapping triangle corners.
    t=s.symbols('t1:5',positive=True);a,b,rho=s.symbols('a b rho',positive=True)
    Lap=s.Matrix([[1/t[0]+1/t[3]+1/a,-1/t[0],-1/a],
                  [-1/t[0],1/t[0]+1/t[1]+1/b,-1/t[1]],
                  [-1/a,-1/t[1],1/t[1]+1/t[2]+1/a]])
    Us=s.factor(Lap.det()*s.prod(t)*a*b)
    corner=s.Poly(s.expand(Us.subs({t[0]:rho*t[0],t[1]:rho*t[1],a:rho*a})),rho)
    assert min(k[0] for k,c in corner.terms())==1
    result={'status':'complete fg numerator and exact proper-time Gaussian fixture; no integrated bound',
            'proper_times':[str(x) for x in times],
            'common_unreported_prefactor':'exp(-5 m_h^2-7 m_G^2)/[(4pi)^6 U^2], plus charge/color and graph factors',
            'reduced_graph_Laplacian':[[str(L[i,j]) for j in range(3)] for i in range(3)],
            'Symanzik_U_at_fixture':str(U),'Symanzik_U_symbolic':str(s.expand(Us)),
            'chirality_mass_category_coefficients':len(co),
            'nonzero_Gaussian_term_contributions':terms,
            'flavor_paths_with_CP_odd_components':paths,
            'full_CP_odd_gaussian_exponential_coefficients':{str(k):str(v) for k,v in sorted(full.items())},
            'spin_only_CP_odd_gaussian_exponential_coefficients':{str(k):str(v) for k,v in sorted(spin.items())},
            'closed_phase_and_covariant_endpoints_change_the_result':True,
            'leading_global_UV_massless_numerator_fixture_zero':True,
            'triangle_corner_U_leading_coefficient':str(s.expand(corner.coeff_monomial(rho))),
            'proper_triangle_corners':[['t1','t2','a'],['t2','t3','b'],['t3','t4','a'],['t4','t1','b']],
            'exact_vertex_corner':vertex_corner(),
            'forest_subtracted_absolute_majorant_completed':False,
            'matching_coefficient_completed':False,
            'all_checks_passed':True}
    text=json.dumps(result,indent=2,sort_keys=True)+'\n'
    (HERE/'scalar_proper_time_results.json').write_text(text)
    print(text,end='')


if __name__=='__main__':main()
