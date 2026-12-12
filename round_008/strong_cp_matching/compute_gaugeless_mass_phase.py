#!/usr/bin/env python3
"""Renormalized p=0 scalar-Yukawa mass phase, not full topological matching.

Uses the no-vector chirality-flip functions of S.P. Martin,
hep-ph/0509115v2, eq. (4.5), with all four real SM Higgs components.
The up and six-state down masses are recomputed from round007's literal inputs.
No external source is fetched by this program.
"""
from __future__ import annotations

import functools
import importlib.util
import itertools
from collections import defaultdict
from pathlib import Path
import mpmath as mp

ROOT = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location(
    "weak_flavor_input", ROOT / "round_007/strong_cp_irreducible/verify_weak_flavor_reduction.py")
_prev = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_prev)


def maxabs(A):
    return max(abs(z) for z in A)


def model(dps=85, variant="physical"):
    # The inherited eigensolver checks require >70 decimal places. Compute its
    # input at guard precision, then perform the new calculation at requested dps.
    with mp.workdps(max(95, dps + 25)):
        _, md, mu, O, R, S, V, Z, Yh, Vref, N, vev = _prev.parameters()
    mp.mp.dps = dps
    if variant == "unitary":
        V = Vref
        Yh = mp.diag([md[0]/vev,md[1]/vev,md[2]/vev,0,0,0])
    elif variant == "conjugate":
        V = V.conjugate()
        Yh = Yh.conjugate()
    elif variant == "real":
        V = O.T * R[:3,:]
    elif variant == "degenerate_up":
        mu = [mu[2]]*3
    elif variant == "rephased":
        pu = mp.diag([mp.exp(mp.j*mp.mpf(i+1)/7) for i in range(3)])
        pd = mp.diag([mp.exp(mp.j*mp.mpf(i+1)/11) for i in range(6)])
        V = pu.H*V*pd
        Yh = pd.H*Yh*pd
    elif variant != "physical":
        raise ValueError(variant)
    D = list(mu)+list(md)
    Y = [mp.matrix(9,9) for _ in range(4)]
    for i in range(3):
        Y[0][i,i] = mu[i]/vev
        Y[1][i,i] = -mp.j*mu[i]/vev
    for a,b in itertools.product(range(6),repeat=2):
        Y[0][3+a,3+b] = Yh[a,b]
        Y[1][3+a,3+b] = mp.j*Yh[a,b]
    for i,a in itertools.product(range(3),range(6)):
        Y[2][i,3+a] = V[i,a]*md[a]/vev
        Y[2][3+a,i] = -mp.conj(V[i,a])*mu[i]/vev
        Y[3][i,3+a] = mp.j*V[i,a]*md[a]/vev
        Y[3][3+a,i] = mp.j*mp.conj(V[i,a])*mu[i]/vev
    y=[]
    for A in Y:
        yy=mp.matrix(18,18)
        for i,j in itertools.product(range(9),repeat=2):
            yy[i,9+j]=mp.conj(A[i,j])
            yy[9+j,i]=mp.conj(A[i,j])
        y.append(yy)
    return D, y, vev


def pair(i):
    return (i+9)%18


def coefficients(D, y, vev):
    """Half of inverse-Weyl-mass trace of eq.(4.5), before loop factors.

    M1/M2/M4 name the first, second+third, and fourth M terms.
    V1/V2/V4 name the analogous nested fermion-insertion terms.
    Degenerate G0/G1/G2 masses are combined only after their separate y vertices.
    """
    masses=D+D
    P=mp.matrix(18,18)
    for i in range(18):P[i,pair(i)]=1
    di=mp.diag([1/x for x in masses])
    outer={(i,j):y[i].T*di*P*y[j]/2 for i,j in itertools.product(range(4),repeat=2)}
    co=defaultdict(lambda:mp.mpc(0))
    for i,j in itertools.product(range(4),repeat=2):
        si,sj=int(i!=0),int(j!=0)
        for K,L in itertools.product(range(18),repeat=2):
            o=outer[i,j][L,K]
            if not o:continue
            for N in range(18):
                k=(si,K%9,L%9,sj,N%9)
                co['M1',k] += o*mp.conj(y[i][K,N])*mp.conj(y[j][L,pair(N)])*masses[N]
                co['M2',k] += o*mp.conj(y[i][K,N])*y[j][pair(L),N]*masses[L]
                k2=(sj,L%9,K%9,si,N%9)
                co['M2',k2] += o*y[i][pair(K),N]*mp.conj(y[j][L,N])*masses[K]
                co['M4',k] += o*y[i][pair(K),N]*y[j][pair(L),pair(N)]*masses[K]*masses[L]*masses[N]
        for K,L in itertools.product(range(18),repeat=2):
            o=outer[i,i][K,L]
            if not o:continue
            for N in range(18):
                k=(si,K%9,L%9,N%9,sj)
                co['V1',k] += o*mp.conj(y[j][K,N])*mp.conj(y[j][L,pair(N)])*masses[N]
                co['V2',k] += o*mp.conj(y[j][K,N])*y[j][pair(L),N]*masses[L]
                k2=(si,L%9,K%9,N%9,sj)
                co['V2',k2] += o*y[j][pair(K),N]*mp.conj(y[j][L,N])*masses[K]
                co['V4',k] += o*y[j][pair(K),N]*y[j][pair(L),pair(N)]*masses[K]*masses[L]*masses[N]
    # Scalar-cubic M terms. Strip the shared mh^2/vev, as only the exact zero
    # of their CP coefficients is needed. It has no bearing on the M/V sum.
    cubic=defaultdict(lambda:mp.mpc(0))
    for i,j,k in itertools.product(range(4),repeat=3):
        ijk=sorted((i,j,k))
        if ijk==[0,0,0]:lam=3
        elif ijk[0]==0 and ijk[1]==ijk[2]:lam=1
        else:continue
        for K,L in itertools.product(range(18),repeat=2):
            key=(int(i!=0),int(j!=0),L%9,K%9,int(k!=0))
            o=outer[i,j][L,K]
            cubic['T1',key] += o*lam*mp.conj(y[k][K,L])
            cubic['T2',key] += o*lam*y[k][pair(K),pair(L)]*masses[K]*masses[L]
    # All allowed scalar two-point insertions are diagonal in h,G0,G1,G2.
    # Fermion-bubble off-diagonal entries vanish separately after the real part.
    bubble=mp.mpf(0)
    for i,j in itertools.combinations(range(4),2):
        for L,N in itertools.product(range(18),repeat=2):
            bubble=max(bubble,abs(mp.re(y[i][L,N]*mp.conj(y[j][L,N]))),
                       abs(mp.re(y[i][L,N]*y[j][pair(L),pair(N)])*masses[L]*masses[N]))
    scalar_outer=mp.mpf(0)
    for i in range(4):
        for K in range(9):
            val=sum(outer[i,i][a,pair(a)]*masses[a] for a in [K,K+9])
            scalar_outer=max(scalar_outer,abs(mp.im(val)))
    zeroaudit={
        'M_three_mass_insertions_CP_max':max(abs(mp.im(c)) for (t,k),c in co.items() if t=='M4'),
        'V_three_mass_insertions_CP_max':max(abs(mp.im(c)) for (t,k),c in co.items() if t=='V4'),
        'cubic_CP_max_with_common_mh2_over_v_removed':max(abs(mp.im(c)) for c in cubic.values()),
        'offdiagonal_scalar_fermion_bubble_real_coefficient_max':bubble,
        'diagonal_scalar_insertion_outer_CP_max':scalar_outer,
    }
    co.update(cubic)
    return co, zeroaudit


def precision_cache(fn):
    cache={}
    def wrapped(*args):
        key=(mp.mp.prec,)+args
        if key not in cache:cache[key]=fn(*args)
        return cache[key]
    return wrapped


class Masters:
    """MSbar vacuum integrals. Squared masses and mu^2 have dimension GeV^2."""
    def __init__(self, q2):
        self.q2=mp.mpf(q2)
        self.I=precision_cache(self._I)
        self.U=precision_cache(self._U)
        self.M=precision_cache(self._M)
        self.kernel=precision_cache(self._kernel)

    def A(self,x):
        return x*(mp.log(x/self.q2)-1) if x else mp.mpf(0)

    @staticmethod
    def dd(f,x,y):
        if x==y:return mp.diff(f,x)
        return (f(x)-f(y))/(x-y)

    def B(self,x,y):
        return -self.dd(self.A,x,y)

    def _I(self,x,y,z):
        x,y,z=sorted((x,y,z))
        if x==0:
            x,y=z,y
            if x==0:return mp.mpf(0)
            lx=mp.log(x/self.q2)
            if y==0:return x*(-lx*lx/2+2*lx-mp.mpf('2.5')-mp.pi**2/6)
            ly=mp.log(y/self.q2)
            if x==y:return x*(-lx*lx+4*lx-5)
            return (-(x-y)*mp.polylog(2,1-y/x)-(x-y)*lx*lx/2-y*lx*ly
                    +2*x*lx+2*y*ly-mp.mpf('2.5')*(x+y))
        lx,ly,lz=[mp.log(t/self.q2) for t in (x,y,z)]
        r=mp.sqrt(x*x+y*y+z*z-2*x*y-2*x*z-2*y*z)
        a=2*x/(z+x-y+r); b=2*y/(z+y-x+r)
        xi=r*(2*mp.log(a)*mp.log(b)-mp.log(x/z)*mp.log(y/z)
              -2*mp.polylog(2,a)-2*mp.polylog(2,b)+mp.pi**2/3)
        result=((x-y-z)*ly*lz/2+(y-x-z)*lx*lz/2+(z-x-y)*lx*ly/2
                +2*(x*lx+y*ly+z*lz)-mp.mpf('2.5')*(x+y+z)-xi/2)
        assert abs(mp.im(result))<mp.power(10,-mp.mp.dps+10)*max(x,y,z,1)
        return mp.re(result)

    def _U(self,x,y,z,u):
        return -self.dd(lambda a:self.I(a,z,u),x,y)

    def _M(self,x,y,z,u,v):
        return self.dd(lambda a:self.dd(lambda b:self.I(a,b,v),y,u),x,z)

    def _kernel(self,t,args):
        x,y,z,u,v=args
        if t=='M1':
            return ((x+u-v)*self.M(x,y,z,u,v)-self.U(y,u,z,v)
                    -self.U(z,x,y,v)+self.B(x,z)*self.B(y,u))/2
        if t=='M2':
            return ((x-y-v)*self.M(x,y,z,u,v)+self.U(x,z,u,v)
                    -self.U(y,u,z,v)+self.B(x,z)*self.B(y,u))/2
        if t=='M4':return -self.M(x,y,z,u,v)
        if t=='T1':
            return ((v-z-u)*self.M(x,y,z,u,v)+self.U(z,x,y,v)+self.U(u,y,x,v)
                    -self.B(x,z)*self.B(y,u))/2
        if t=='T2':return -self.M(x,y,z,u,v)
        if t=='V1':return self.dd(lambda a:a*self.U(x,a,u,v),y,z)
        if t=='V2':
            return self.dd(lambda a:(a+u-v)*self.U(x,a,u,v)
                           +(self.A(u)-self.A(v))*self.B(x,a),y,z)/2
        if t=='V4':return self.dd(lambda a:self.U(x,a,u,v),y,z)
        raise ValueError(t)


def evaluate(D,y,co,mu=mp.mpf(100000),mh=mp.mpf(125),vev=mp.mpf(246)):
    loop=(16*mp.pi**2)**2
    master=Masters(mu**2)
    scalar=[mh**2,mp.mpf(0)]
    squared=[d*d for d in D]
    parts={}; absolute={}; kernel_max={}; discarded={}
    # Retain every numerically nonzero CP coefficient, including tiny roundoff
    # in algebraically real words. No significance cutoff selects diagrams.
    cutoff=mp.mpf(0)
    for t in ['M1','M2','M4','V1','V2','V4','T1','T2']:
        vals=[];ext=[];omitted=mp.mpf(0)
        for (typ,k),val in co.items():
            if typ!=t:continue
            c=mp.im(val)
            if c==0:
                omitted+=abs(c)
                continue
            x,a,b,cidx,e=k
            if t.startswith('M'):
                args=(scalar[x],squared[a],squared[b],scalar[cidx],squared[e])
            elif t.startswith('T'):
                args=(scalar[x],scalar[a],squared[b],squared[cidx],scalar[e])
                c*=mh**2/vev
            else:args=(scalar[x],squared[a],squared[b],squared[cidx],scalar[e])
            kernel=master.kernel(t,args)
            vals.append(c*kernel)
            ext.append(abs(kernel))
        parts[t]=mp.fsum(vals)/loop
        absolute[t]=mp.fsum(abs(q) for q in vals)/loop
        kernel_max[t]=max(ext,default=mp.mpf(0))
        discarded[t]=omitted
    # One-loop Omega, written in Weyl conventions, and its determinant square.
    masses=D+D;P=mp.matrix(18,18)
    for i in range(18):P[i,pair(i)]=1
    omega=mp.matrix(18,18)
    for i in range(4):
        masskernel=mp.diag([m*master.B(m*m,scalar[int(i!=0)]) for m in masses])*P
        omega-=y[i]*masskernel*y[i]
    direct=omega[:9,9:].conjugate()
    left=direct*mp.diag([1/m for m in D])
    oneaudit={'one_loop_left_factor_Hermiticity_residual':maxabs(left-left.H),
              'one_loop_mass_trace_imaginary':abs(mp.im(mp.fsum(left[k,k] for k in range(9)))),
              'one_loop_logdet_square_imaginary':abs(mp.im(mp.fsum((left*left)[k,k] for k in range(9))))}
    return {'mass_phase':mp.fsum(parts.values()),'parts':parts,'absolute_sums':absolute,
            'kernel_absolute_maxima':kernel_max,'discarded_CP_coefficient_l1':discarded,
            'coefficient_cutoff':cutoff,'one_loop_audit':oneaudit}
