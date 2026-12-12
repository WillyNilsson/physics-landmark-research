#!/usr/bin/env python3
"""Mixed charged-Higgs/new-singlet p=0 mass phase in the gaugeless subtheory.

New gauge couplings are set to zero as well, so the two new Goldstone modes
are physical massless scalars. This is not a finite-gauge matching result.
"""
from __future__ import annotations
import importlib.util,itertools
from collections import defaultdict
import mpmath as mp
from compute_gaugeless_mass_phase import ROOT,model,pair,Masters,maxabs,_prev


def singlet_model(dps=85,delta=mp.mpf(1),variant='physical'):
    D,ys,v=model(dps,variant)
    if variant not in ['physical','conjugate']:
        raise ValueError('The singlet model currently uses physical or CP-conjugate mass convention')
    with mp.workdps(max(95,dps+25)):
        _,md,mu,O,R,S,V,Z,Yh,Vref,N,vev=_prev.parameters()
    spec=importlib.util.spec_from_file_location('singlet_tree',ROOT/'round_006/strong_cp_spectrum/compute_spectrum.py')
    old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
    mp.mp.dps=dps
    tree=old.Model()
    h=tree.tree_hessian(tree.point)[4:12,4:12]*tree.scale**2
    eigenmodes=[]
    for parity,indices in [('even',[0,2,4,7]),('odd',[1,3,5,6])]:
        block=mp.matrix([[h[i,j] for j in indices] for i in indices])
        ev,U=mp.eigsy(block)
        for k,m2 in enumerate(ev):
            mode=mp.matrix(8,1)
            for i,j in enumerate(indices):mode[j]=U[i,k]
            if abs(m2)<mp.mpf('1e-50'):
                assert parity=='odd'
                m2=mp.mpf(0)
            assert m2>=0
            eigenmodes.append((m2,mode,parity))
    eigenmodes.sort(key=lambda t:(t[0],t[2]))
    assert len([1 for m2,_,_ in eigenmodes if not m2])==2
    # The original four-component neutral derivatives before P rephasing.
    raw=[mp.matrix(6,6) for _ in range(8)]
    root2=mp.sqrt(2)
    raw[0][3,3]=tree.ld/root2
    raw[0][4,0]=raw[0][5,1]=1/root2
    raw[1][3,3]=mp.j*tree.ld/root2
    raw[1][4,0]=raw[1][5,1]=-mp.j/root2
    raw[4][3,4]=-1/root2
    raw[5][3,4]=-mp.j/root2
    raw[6][3,5]=-1/root2
    raw[7][3,5]=-mp.j/root2
    P=mp.diag([1,mp.j,1,1,1,mp.j])
    mass_y=[R.T*P.H*A*P*S for A in raw]
    scalar_m2=[mp.mpf(125)**2,mp.mpf(0),mp.mpf(0),mp.mpf(0)]
    parities=[]
    cp_audit=mp.mpf(0)
    for m2,U,parity in eigenmodes:
        A=sum((U[i]*mass_y[i] for i in range(8)),mp.matrix(6,6))*delta
        if variant=='conjugate':A=A.conjugate()
        bad=A.apply(mp.im if parity=='even' else mp.re)
        cp_audit=max(cp_audit,maxabs(bad))
        yy=mp.matrix(18,18)
        for i,j in itertools.product(range(6),repeat=2):
            yy[3+i,12+j]=mp.conj(A[i,j]);yy[12+j,3+i]=mp.conj(A[i,j])
        ys.append(yy);scalar_m2.append(m2);parities.append(parity)
    assert cp_audit<mp.mpf('1e-60')
    # Group only exactly identical scalar masses; distinct real eigenmodes
    # were retained as separate vertices before this grouping.
    classes=[];sm=[]
    for m2 in scalar_m2:
        if m2 not in sm:sm.append(m2)
        classes.append(sm.index(m2))
    return D,ys,v,sm,classes,{'new_scalar_masses_squared':scalar_m2[4:],
                            'CP_prime_parities':parities,'neutral_CP_prime_vertex_residual':cp_audit,
                            'delta':delta,'new_global_Goldstone_count':2}


def mixed_coefficients(D,y,classes):
    masses=D+D;P=mp.matrix(18,18)
    for i in range(18):P[i,pair(i)]=1
    di=mp.diag([1/m for m in masses])
    pairs=[(i,j) for i in range(len(y)) for j in range(len(y))
           if ((i in [2,3] and j>=4) or (j in [2,3] and i>=4))]
    outer={(i,j):y[i].T*di*P*y[j]/2 for i,j in pairs}
    for i,j in pairs:
        if (i,i) not in outer:outer[i,i]=y[i].T*di*P*y[i]/2
    co=defaultdict(lambda:mp.mpc(0))
    for i,j in pairs:
        si,sj=classes[i],classes[j]
        for K,L in itertools.product(range(18),repeat=2):
            o=outer[i,j][L,K]
            if o:
                for N in range(18):
                    k=(si,K%9,L%9,sj,N%9)
                    co['M1',k]+=o*mp.conj(y[i][K,N])*mp.conj(y[j][L,pair(N)])*masses[N]
                    co['M2',k]+=o*mp.conj(y[i][K,N])*y[j][pair(L),N]*masses[L]
                    k2=(sj,L%9,K%9,si,N%9)
                    co['M2',k2]+=o*y[i][pair(K),N]*mp.conj(y[j][L,N])*masses[K]
                    co['M4',k]+=o*y[i][pair(K),N]*y[j][pair(L),pair(N)]*masses[K]*masses[L]*masses[N]
            o=outer[i,i][K,L]
            if o:
                for N in range(18):
                    k=(si,K%9,L%9,N%9,sj)
                    co['V1',k]+=o*mp.conj(y[j][K,N])*mp.conj(y[j][L,pair(N)])*masses[N]
                    co['V2',k]+=o*mp.conj(y[j][K,N])*y[j][pair(L),N]*masses[L]
                    k2=(si,L%9,K%9,N%9,sj)
                    co['V2',k2]+=o*y[j][pair(K),N]*mp.conj(y[j][L,N])*masses[K]
                    co['V4',k]+=o*y[j][pair(K),N]*y[j][pair(L),pair(N)]*masses[K]*masses[L]*masses[N]
    return co


def evaluate_mixed(D,y,co,sm,classes,mu=mp.mpf(100000)):
    master=Masters(mu**2);ds=[d*d for d in D];loop=(16*mp.pi**2)**2
    parts={};absolute={};maximum={}
    for typ in ['M1','M2','M4','V1','V2','V4']:
        terms=[];ks=[]
        for (t,key),coef in co.items():
            if t!=typ:continue
            cp=mp.im(coef)
            if not cp:continue
            x,a,b,c,e=key
            args=(sm[x],ds[a],ds[b],sm[c],ds[e]) if t.startswith('M') else (sm[x],ds[a],ds[b],ds[c],sm[e])
            k=master.kernel(t,args);terms.append(cp*k);ks.append(abs(k))
        parts[typ]=mp.fsum(terms)/loop;absolute[typ]=mp.fsum(abs(q) for q in terms)/loop
        maximum[typ]=max(ks,default=mp.mpf(0))
    # The cross term cannot be dropped: the pure-singlet one-loop correction
    # is CP-prime real, but its left multiplicative factor need not be Hermitian.
    masses=D+D;P=mp.matrix(18,18)
    for i in range(18):P[i,pair(i)]=1
    inv=P*mp.diag([1/m for m in masses])
    omegas=[]
    for ids in [[2,3],list(range(4,len(y)))]:
        omega=mp.matrix(18,18)
        for i in ids:
            middle=mp.diag([m*master.B(m*m,sm[classes[i]]) for m in masses])*P
            omega-=y[i]*middle*y[i]
        omegas.append(omega)
    cross=inv*omegas[0]*inv*omegas[1]
    determinant_product=-mp.im(mp.fsum(cross[i,i] for i in range(18)))/2/loop
    parts['one_loop_logdet_cross']=determinant_product
    return {'mass_phase_mixed':mp.fsum(parts.values()),'parts':parts,'absolute_sums':absolute,
            'kernel_absolute_maxima':maximum,'mu_GeV':mu}
