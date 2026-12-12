#!/usr/bin/env python3
"""Exact polynomial/resolvent zero for the mixed nested scalar-Yukawa class.

This proves a scoped zero in the all-gauge-zero aligned benchmark. It is not a
vanishing statement for finite-gauge matching or the total physical angle.
"""
from pathlib import Path
import itertools
import json
import sympy as s
HERE=Path(__file__).resolve().parent


def main():
    m1,m2,d,f,u,F=s.symbols('m1 m2 d f u F',real=True,nonzero=True)
    M=s.Matrix([[m1,0,0,0,0],[0,m2,0,0,0],[0,0,d,-u,-u],[f,0,0,F,0],[0,f,0,0,F]])
    H=M*M.T;P=s.diag(0,0,1,0,0);I=s.eye(5);c=d*d+2*u*u
    CX=s.zeros(5);CX[2,2]=d/(s.sqrt(2)*f);CX[3,0]=CX[4,1]=1/s.sqrt(2)
    Ci=CX.copy();Ci[2,2]*=s.I;Ci[3,0]*=-s.I;Ci[4,1]*=-s.I
    p=H*((c+F*F)*I-H)/(2*F*F*f*f)
    assert s.simplify(CX*M.inv()*CX*M.T-P*p)==s.zeros(5)
    assert s.simplify(Ci*M.inv()*Ci*M.T-P*(p-d*d/(f*f)*I))==s.zeros(5)
    eta1,eta2=s.symbols('eta1 eta2',complex=True)
    Ce=s.zeros(5);Ce[2,3]=eta1;Ce[2,4]=eta2
    assert s.simplify(Ce*M.inv()*Ce)==s.zeros(5)
    E=s.zeros(5);E[0,1]=1;E[1,0]=-1
    assert P*E==s.zeros(5) and P*H*E==s.zeros(5) and E*P==s.zeros(5)
    # Polynomial division behind the all-z resolvent argument.
    z,x=s.symbols('z x');a=c+F*F;den=2*F*F*f*f
    assert s.expand(x*(a-x)-((-x+a+z)*(z+x)-z*(a+z)))==0
    # Generic real neutral 2x2 vertex, arbitrary complex charged-current row.
    # This is an exact component audit of all three nested Weyl contractions.
    mu,A,B,C,D,r,t,v,w=s.symbols('mu A B C D r t v w',real=True,nonzero=True)
    masses=[mu,m1,m2]*2
    neutral=s.Matrix([[A,B],[C,D]])
    phase_row=s.Matrix([[r+s.I*t,v+s.I*w]])
    def weyl(Y):return s.zeros(3).row_join(s.conjugate(Y)).col_join(s.conjugate(Y).T.row_join(s.zeros(3)))
    Y=s.zeros(3);Y[1:3,1:3]=neutral;yn=weyl(Y)
    charged=[]
    for tag in [0,1]:
        Y=s.zeros(3)
        for j,mj in enumerate([m1,m2]):
            Y[0,j+1]=(1 if tag==0 else s.I)*phase_row[j]*mj
            Y[j+1,0]=(-1 if tag==0 else s.I)*s.conjugate(phase_row[j])*mu
        charged.append(weyl(Y))
    pair=lambda k:(k+3)%6
    PP=s.zeros(6)
    for k in range(6):PP[k,pair(k)]=1
    # Treat K=C M^{-1} C as independent: the component audit then holds for
    # arbitrary dimension, pair by pair, without identities particular to C.
    Kmat=s.Matrix([[A,B],[C,D]])
    outer=s.zeros(6)
    outer[1:3,4:6]=Kmat/2
    outer[4:6,1:3]=Kmat.T/2
    q11,q12,q22=s.symbols('q11 q12 q22',real=True)
    divided=s.Matrix([[q11,q12],[q12,q22]])
    values={typ:0 for typ in ['V1','V2','V4']}
    for yy in charged:
        for K,L in itertools.product([1,2,4,5],repeat=2):
            o=outer[K,L];kernel=divided[(K%3)-1,(L%3)-1]
            for N in [0,3]:
                values['V1']+=o*s.conjugate(yy[K,N])*s.conjugate(yy[L,pair(N)])*masses[N]*kernel
                values['V2']+=o*(s.conjugate(yy[K,N])*yy[pair(L),N]*masses[L]+yy[pair(K),N]*s.conjugate(yy[L,N])*masses[K])*kernel
                values['V4']+=o*yy[pair(K),N]*yy[pair(L),pair(N)]*masses[K]*masses[L]*masses[N]*kernel
    hd=s.diag(m1*m1,m2*m2)
    J=Kmat*s.diag(m1,m2)
    cp=(s.conjugate(phase_row).T*phase_row).applyfunc(s.im)
    Frechet=s.matrix_multiply_elementwise(divided,cp)
    t0=s.trace(J*Frechet);t1=s.trace(hd*J*Frechet)
    wanted={'V1':2*mu*mu*t0,'V2':-2*(t1+mu*mu*t0),'V4':2*mu*mu*t1}
    residual={typ:s.simplify(s.im(s.expand(values[typ]))-wanted[typ]) for typ in values}
    assert all(vv==0 for vv in residual.values()),residual
    out={
        'status':'Exact scoped mixed nested V cancellation identities verified',
        'mass_texture_polynomial_identity_even':True,
        'mass_texture_polynomial_identity_odd':True,
        'eta_chi_outer_double_vertex_zero':True,
        'PE_PHE_EP_zero':True,
        'all_z_polynomial_division_identity':True,
        'generic_two_down_component_Weyl_contraction_residuals':{k:str(vv) for k,vv in residual.items()},
        'nested_trace_mapping_without_common_1_over_v2':{
            'V1':'2 mu^2 Tr[J Df(H)[E]]',
            'V2':'-2 Tr[(H+mu^2 I) J Df(H)[E]]',
            'V4':'2 mu^2 Tr[H J Df(H)[E]]'},
        'scope':'All-gauge-zero aligned benchmark, mixed charged Higgs/new-singlet nested fermion-insertion class. Physical nonzero scalar masses and two global Goldstones treated by the stated scalar basis. Not direct topological matching or total theta.',
        'proof':'See MIXED_NESTED_ZERO.md; the all-size identity follows by summing the displayed pairwise component contractions.'}
    (HERE/'nested_resolvent_zero_results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))

if __name__=='__main__':main()
