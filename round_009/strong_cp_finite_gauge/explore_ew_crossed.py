#!/usr/bin/env python3
"""p=0 crossed numerators and kernels; not the complete gauge amplitude.

The companion verifier audits the dimensional poles and Wick sign before
assigning the finite crossed mass-phase value. Direct theta is excluded.
"""
from __future__ import annotations

import itertools,json,functools
from collections import defaultdict
from pathlib import Path
import mpmath as mp
import sympy as sp
from finite_gauge_model import model,_prev
from compute_gaugeless_mass_phase import Masters


@functools.lru_cache(None)
def spin_polynomials():
    o=sp.zeros(2);one=sp.eye(2);j=sp.I
    sigma=[sp.Matrix([[0,1],[1,0]]),sp.Matrix([[0,-j],[j,0]]),sp.diag(1,-1)]
    gam=[sp.BlockMatrix([[o,one],[one,o]]).as_explicit()]
    gam += [j*sp.BlockMatrix([[o,s],[-s,o]]).as_explicit() for s in sigma]
    PL=sp.diag(1,1,0,0);PR=sp.eye(4)-PL;proj=[PL,PR]
    k0,k1,l0,l1=sp.symbols('k0 k1 l0 l1',real=True)
    k=k0*gam[0]+k1*gam[1];l=l0*gam[0]+l1*gam[1]
    nums=[k,k+l,l]
    result={}
    for ta,tb in itertools.product(['S','V'],repeat=2):
        for use in [(0,0,0),(1,1,0),(1,0,1),(0,1,1)]:
            state=1;chis=[]
            for idx,typ in enumerate([ta,tb,ta,tb]):
                chi=state if typ=='S' else 1-state
                chis.append(chi)
                state=chi
                if idx<3 and use[idx]:state=1-state
            assert state==1
            val=0
            for ia,ib in itertools.product(range(4) if ta=='V' else [0],range(4) if tb=='V' else [0]):
                spin=PR.copy()
                for idx,typ in enumerate([ta,tb,ta,tb]):
                    pol=ia if idx in [0,2] else ib
                    spin=spin*((gam[pol] if typ=='V' else sp.eye(4))*proj[chis[idx]])
                    if idx<3:spin=spin*((-sp.I*nums[idx]) if use[idx] else sp.eye(4))
                val+=sp.trace(spin)/2
            val=sp.expand(val)
            if not any(use):co=[val,0,0,0]
            else:
                a=val.subs({k0:1,k1:0,l0:0,l1:0})
                b=val.subs({k0:0,k1:0,l0:1,l1:0})
                c=val.subs({k0:1,k1:0,l0:1,l1:0})-a-b
                assert sp.expand(val-a*(k0*k0+k1*k1)-b*(l0*l0+l1*l1)-c*(k0*l0+k1*l1))==0
                co=[0,a,b,c]
            result[ta+tb,use]={'chirality':chis,'polynomial':co}
    return result


@functools.lru_cache(None)
def dimensional_spin_polynomials():
    dim,p2,q2,dot=sp.symbols('dim p2 q2 dot',real=True)
    # Pairing recursion for Tr(gamma_1 ... gamma_2n)/Tr(1). Summed vector
    # indices are degree-two graph nodes; closed metric cycles yield dim.
    def pairings(seq):
        if not seq:return [(1,[])]
        out=[]
        for j in range(1,len(seq)):
            for sign,edges in pairings(seq[1:j]+seq[j+1:]):
                out.append(((-1)**(j-1)*sign,[(seq[0],seq[j])]+edges))
        return out
    dots={('p','p'):p2,('q','q'):q2,('r','r'):p2+q2+2*dot,
          ('p','q'):dot,('p','r'):p2+dot,('q','r'):q2+dot}
    def contract(edges):
        nodes=set(x for pair in edges for x in pair);parent={x:x for x in nodes}
        def find(x):
            while parent[x]!=x:x=parent[x]
            return x
        for x,y in edges:parent[find(x)]=find(y)
        groups={}
        for x in nodes:groups.setdefault(find(x),[]).append(x)
        val=1
        for group in groups.values():
            ext=[x[0] for x in group if x[0] in 'pqr']
            if not ext:val*=dim
            else:
                assert len(ext)==2
                val*=dots[tuple(sorted(ext))]
        return val
    result={}
    for ta,tb in itertools.product(['S','V'],repeat=2):
        for use in [(0,0,0),(1,1,0),(1,0,1),(0,1,1)]:
            seq=[]
            for i,typ in enumerate([ta,tb,ta,tb]):
                if typ=='V':seq.append(('A',0) if i in [0,2] else ('B',0))
                if i<3 and use[i]:seq.append(('prq'[i],i))
            val=sp.expand((-sp.I)**sum(use)*sum(sign*contract(edges) for sign,edges in pairings(seq)))
            pol=[val if not any(use) else 0,
                 val.coeff(p2),val.coeff(q2),val.coeff(dot)]
            if not any(use):pol[1:]=[0,0,0]
            assert [sp.expand(x.subs(dim,4)) if hasattr(x,'subs') else x for x in pol]==spin_polynomials()[ta+tb,use]['polynomial']
            result[ta+tb,use]={'chirality':spin_polynomials()[ta+tb,use]['chirality'],
                'polynomial':pol,'dimension':dim}
    return result


def ew_vertices(dps=70,gaugeless_scalars=False,variant='physical'):
    masses,ys,v=model(dps,variant)
    with mp.workdps(max(100,dps+25)):
        _,md,mu,O,R,S,V,Z,Yh,Vref,N,v=_prev.parameters()
    mp.mp.dps=dps
    if variant=='conjugate':V=V.conjugate()
    elif variant=='rephased':
        pu=mp.diag([mp.exp(mp.j*mp.mpf(i+1)/7) for i in range(3)])
        pd=mp.diag([mp.exp(mp.j*mp.mpf(i+1)/11) for i in range(6)])
        V=pu.H*V*pd;Z=pd.H*Z*pd
    elif variant=='real':V=O.T*R[:3,:]
    elif variant=='unitary':V=Vref;Z=mp.diag([1,1,1,0,0,0])
    g=mp.mpf('.65');gy=mp.mpf('.36');gz=mp.sqrt(g*g+gy*gy);sw2=gy*gy/(g*g+gy*gy)
    verts=[]
    scalar_names=['h','G0','G1','G2']
    scalar_m2=[mp.mpf(125)**2,gz*gz*v*v/4,g*g*v*v/4,g*g*v*v/4]
    if gaugeless_scalars:scalar_m2[1:]=[mp.mpf(0)]*3
    for n,y,m2 in zip(scalar_names,ys,scalar_m2):
        C=y[:9,9:18].conjugate()
        verts.append({'name':n,'type':'S','chiral':[C.H,C],'m2':m2})
    for name,factor in [('W1',1),('W2',-mp.j)]:
        L=mp.matrix(9,9)
        L[:3,3:9]=g*factor*V/2;L[3:9,:3]=L[:3,3:9].H
        verts.append({'name':name,'type':'V','chiral':[L,mp.matrix(9,9)],'m2':g*g*v*v/4})
    L=mp.matrix(9,9);Rr=mp.matrix(9,9)
    L[:3,:3]=mp.eye(3)*gz*(mp.mpf('.5')-2*sw2/3)
    Rr[:3,:3]=-mp.eye(3)*gz*2*sw2/3
    L[3:9,3:9]=gz*(-Z/2+mp.eye(6)*sw2/3)
    Rr[3:9,3:9]=mp.eye(6)*gz*sw2/3
    verts.append({'name':'Z','type':'V','chiral':[L,Rr],'m2':gz*gz*v*v/4})
    Q=mp.diag([mp.mpf(2)/3]*3+[-mp.mpf(1)/3]*6)*g*gy/gz
    verts.append({'name':'photon','type':'V','chiral':[Q,Q],'m2':mp.mpf(0)})
    return masses,verts


def crossed_coefficients(dps=70,gaugeless_scalars=False,include_vectors=True,dimensional_order=0,variant='physical'):
    masses,vs=ew_vertices(dps,gaugeless_scalars,variant)
    if not include_vectors:vs=vs[:4]
    inv=mp.diag([1/x for x in masses]);spins=dimensional_spin_polynomials()
    co=defaultdict(lambda:mp.mpc(0))
    for A,B in itertools.product(vs,repeat=2):
        for use in [(0,0,0),(1,1,0),(1,0,1),(0,1,1)]:
            data=spins[A['type']+B['type'],use]
            chi=data['chirality']
            pol=[sp.diff(sp.sympify(x),data['dimension'],dimensional_order).subs(data['dimension'],4)/sp.factorial(dimensional_order) for x in data['polynomial']]
            outer=B['chiral'][chi[3]]*inv*A['chiral'][chi[0]]
            for a,b,c in itertools.product(range(9),repeat=3):
                val=outer[c,a]*B['chiral'][chi[1]][a,b]*A['chiral'][chi[2]][b,c]
                if not val:continue
                for n,i in enumerate([a,b,c]):
                    if not use[n]:val*=masses[i]
                args=(A['m2'],masses[c]**2,masses[a]**2,B['m2'],masses[b]**2)
                for kind,num in enumerate(pol):
                    if num:co[A['type']+B['type'],kind,args]+=val*int(num)
    return co


def pole_coefficient_groups(co):
    # Bare Euclidean masters:
    # P =1/(2eps²)+(B(y,u)+1/2)/eps+..., Q analog with B(x,z),
    # dot =-1/(2eps)+..., M finite. Group every independent remaining B.
    groups=defaultdict(lambda:mp.mpc(0))
    for (typ,kind,args),val in co.items():
        x,y,z,u,v=args
        if kind in [1,2]:
            groups[typ,'double','constant']+=val/2
            groups[typ,'single','constant']+=val/2
            pair=(y,u) if kind==1 else (x,z)
            groups[typ,'single',tuple(sorted(pair))]+=val
        elif kind==3:groups[typ,'single','constant']-=val/2
    return {str(k):mp.im(v) for k,v in groups.items()}


@functools.lru_cache(None)
def cubic_species():
    # Derive the species list from the real Higgs kinetic representation and
    # potential, rather than assuming a connector catalogue from memory.
    I=sp.I;g=sp.Rational(3,5);gy=sp.Rational(4,5);cw=g;sw=gy
    pauli=[sp.Matrix([[0,1],[1,0]])/2,
           sp.Matrix([[0,-I],[I,0]])/2,sp.diag(1,-1)/2]
    generators=[]
    for T in pauli+[sp.eye(2)/2]:
        coupling=g if len(generators)<3 else gy
        R=sp.zeros(4)
        for i,j in itertools.product(range(2),repeat=2):
            R[2*i,2*j]=-coupling*sp.im(T[i,j])
            R[2*i,2*j+1]=-coupling*sp.re(T[i,j])
            R[2*i+1,2*j]=coupling*sp.re(T[i,j])
            R[2*i+1,2*j+1]=-coupling*sp.im(T[i,j])
        generators.append(R)
    gs=[generators[0],generators[1],cw*generators[2]-sw*generators[3],
        sw*generators[2]+cw*generators[3]]
    gnames=['W1','W2','Z','photon'];snames=['G1','G2','h','G0']
    q=sp.symbols('q0:4',real=True);v=sp.Integer(7);point=sp.Matrix([0,0,v,0])
    pot=(sum(x*x for x in q)-v*v)**2
    subs=dict(zip(q,point));out=set()
    for i,j,k in itertools.combinations_with_replacement(range(4),3):
        if sp.diff(pot,q[i],q[j],q[k]).subs(subs):out.add(tuple(sorted([snames[i],snames[j],snames[k]])))
    for a in range(4):
        for i,j in itertools.combinations(range(4),2):
            if gs[a][i,j]:out.add(tuple(sorted([gnames[a],snames[i],snames[j]])))
    for a,b in itertools.combinations_with_replacement(range(4),2):
        deriv=-(gs[a]*gs[b]+gs[b]*gs[a])*point
        for i in range(4):
            if deriv[i]:out.add(tuple(sorted([gnames[a],gnames[b],snames[i]])))
    O=sp.Matrix([[1,0,0,0],[0,1,0,0],[0,0,cw,sw],[0,0,-sw,cw]])
    for a,b,c in itertools.combinations(range(4),3):
        f=g*sum(sp.LeviCivita(i,j,k)*O[i,a]*O[j,b]*O[k,c]
                for i,j,k in itertools.product(range(3),repeat=3))
        if f:out.add(tuple(sorted([gnames[a],gnames[b],gnames[c]])))
    assert len(out)==20
    return sorted(out)


def connector_flavor_audit(dps=80):
    masses,vertices=ew_vertices(dps)
    _,conjugate=ew_vertices(dps,variant='conjugate')
    by={x['name']:x for x in vertices};byc={x['name']:x for x in conjugate}
    triples=cubic_species()
    inv=mp.diag([1/x for x in masses]);out={};count=0
    for tri in triples:
        worst=mp.mpf(0)
        for names in set(itertools.permutations(tri)):
            vs=[by[n] for n in names];vcs=[byc[n] for n in names]
            for use in itertools.product([0,1],repeat=2):
                if (sum(x['type']=='V' for x in vs)+sum(use))%2:continue
                state=1;chis=[]
                for idx,vert in enumerate(vs):
                    chi=state if vert['type']=='S' else 1-state
                    chis.append(chi);state=chi
                    if idx<2 and use[idx]:state=1-state
                assert state==1
                A=vs[2]['chiral'][chis[2]]*inv*vs[0]['chiral'][chis[0]]
                Ac=vcs[2]['chiral'][chis[2]]*inv*vcs[0]['chiral'][chis[0]]
                for a,b in itertools.product(range(9),repeat=2):
                    val=A[b,a]*vs[1]['chiral'][chis[1]][a,b]
                    cp=Ac[b,a]*vcs[1]['chiral'][chis[1]][a,b]
                    factor=(masses[a] if not use[0] else 1)*(masses[b] if not use[1] else 1)
                    worst=max(worst,abs((val-cp)*factor))
                    count+=1
        out[','.join(tri)]=worst
    return {'maximum_CP_conjugation_difference_by_cubic':out,'component_checks':count,
            'cubic_species_derived_from_generators_and_potential':True,
            'scope':'Coupling-only CP-difference audit before Lorentz kernels; zero suffices for no CP effect. A nonzero value is not an amplitude.'}


def integrated_crossed(co,mu='100000'):
    master=Masters(mp.mpf(mu)**2)
    @functools.lru_cache(None)
    def kernel(kind,args):
        x,y,z,u,v=args
        m=master.M(x,y,z,u,v)
        if kind==0:return m
        p2=master.U(y,u,z,v)-x*m
        q2=master.U(x,z,u,v)-y*m
        if kind==1:return p2
        if kind==2:return q2
        return (master.B(x,z)*master.B(y,u)-v*m-p2-q2)/2
    terms=defaultdict(list)
    for (typ,kind,args),val in co.items():
        if mp.im(val):terms[typ].append(mp.im(val)*kernel(kind,args))
    # Raw four-component Euclidean numerator convention. The companion
    # verifier applies the separately derived (-1)^number-of-vectors sign.
    loop=(16*mp.pi**2)**2
    return {'raw_parts':{t:mp.fsum(x)/loop for t,x in terms.items()},
            'absolute_sums':{t:mp.fsum(abs(q) for q in x)/loop for t,x in terms.items()},
            'kernel_count':kernel.cache_info().currsize}


def pointwise(k2='10000',l2='90000',kl='10000',dps=70):
    spins=spin_polynomials();masses,vs=ew_vertices(dps)
    k2,l2,kl=[mp.mpf(x) for x in [k2,l2,kl]]
    c2=k2+l2+2*kl
    inv=mp.diag([1/x for x in masses])
    props=[]
    for q2 in [k2,c2,l2]:props.append([mp.diag([m/(q2+m*m) for m in masses]),mp.diag([1/(q2+m*m) for m in masses])])
    out={}
    for A,B in itertools.product(vs,repeat=2):
        val=mp.mpc(0)
        for use in [(0,0,0),(1,1,0),(1,0,1),(0,1,1)]:
            s=spins[A['type']+B['type'],use]
            cc=[mp.mpf(str(x)) for x in s['polynomial']]
            weight=cc[0]+cc[1]*k2+cc[2]*l2+cc[3]*kl
            if not weight:continue
            mat=inv.copy()
            for idx,vert in enumerate([A,B,A,B]):
                mat=mat*vert['chiral'][s['chirality'][idx]]
                if idx<3:mat=mat*props[idx][use[idx]]
            val+=weight*mp.fsum(mat[i,i] for i in range(9))
        out[A['name']+','+B['name']]=mp.im(val)/(k2+A['m2'])/(l2+B['m2'])
    return {'momenta_GeV2':[str(k2),str(l2),str(kl)],
            'scope':'Raw crossed numerator contractions at one Euclidean momentum point, before complete gauge diagram set and renormalization; no theta interpretation.',
            'individual_imaginary_integrands':{k:mp.nstr(v,30) for k,v in out.items()},
            'SS_sum':mp.nstr(sum(v for key,v in out.items() if key.split(',')[0][0] not in ['W','Z','p'] and key.split(',')[1][0] not in ['W','Z','p']),30)}


if __name__=='__main__':
    print(json.dumps(pointwise(),indent=2))
