#!/usr/bin/env python3
"""Finite gauge/Goldstone data at the unchanged neutral-SM tree benchmark."""
from __future__ import annotations

import importlib.util
from pathlib import Path
import sys
import mpmath as mp

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'round_008/strong_cp_matching'))
from compute_gaugeless_mass_phase import _prev,model,maxabs
from compute_singlet_mass_phase import singlet_model,mixed_coefficients


def finite_model(dps=85,delta_text='.1',xi_new='1',xi_weak='1'):
    mp.mp.dps=dps
    delta=mp.mpf(delta_text)
    with mp.workdps(max(100,dps+25)):
        M,md,mu,O,RL,RR,V,Z,Yh,Vref,N,v=_prev.parameters()
    mp.mp.dps=dps
    spec=importlib.util.spec_from_file_location('finite_tree',ROOT/'round_006/strong_cp_spectrum/compute_spectrum.py')
    tree_module=importlib.util.module_from_spec(spec);spec.loader.exec_module(tree_module)
    mp.mp.dps=dps
    tree=tree_module.Model()
    for name in ['f','w','u']:setattr(tree,name,getattr(tree,name)/delta)
    tree.lam*=delta**2
    tree.ga*=delta;tree.gt*=delta
    tree.K[0,1]=tree.K[1,0]=tree.K[0,2]=tree.K[2,0]=mp.mpf(0)
    for j in range(4,12):tree.point[j]/=delta
    diag=mp.diag([1/tree.gy,1/tree.ga,1/tree.gt])
    ev,U=mp.eigsy(diag*tree.K*diag)
    tree.C=U*mp.diag([1/mp.sqrt(x) for x in ev])*U.T
    tree.generators=tree.make_generators()
    # Keep only new-gauge columns and singlet rows; the EW sector is exactly
    # separate at this boundary. Gamma uses canonically normalized real fields.
    Gamma=tree.gamma(tree.point)[4:12,4:6]*tree.scale
    mv2,OV=mp.eigsy(Gamma.T*Gamma)
    gold=Gamma*OV*mp.diag([1/mp.sqrt(x) for x in mv2])
    hs=tree.tree_hessian(tree.point)[4:12,4:12]*tree.scale**2
    mass2_scalar=hs+mp.mpf(xi_new)*Gamma*Gamma.T
    scalar_evals=mp.eigsy(mass2_scalar,eigvals_only=True)
    directions=[];Ys=[];charges=[]
    for r in range(2):
        # C is symmetric; column OV selects the physical real vector mode.
        ab=tree.C[1:3,1:3]*OV[:,r]
        a,b=ab[0],ab[1]
        QL=mp.diag([0,0,0,a+b,-a,-a])
        QR=mp.diag([0,0,0,b,-a,-a])
        CG=mp.j*(QL*M-M*QR)/mp.sqrt(mv2[r])
        Cs=RL.T*CG*RR
        ys=mp.matrix(18,18)
        for i in range(6):
            for j in range(6):
                ys[3+i,12+j]=ys[12+j,3+i]=mp.conj(Cs[i,j])
        Ys.append(ys);charges.append((a,b,QL,QR))
        directions.append({'a':a,'b':b,'eta_coefficient':2*a+b,
                           'canonical_real_singlet_direction':list(gold[:,r])})
    # Independently obtain the scalar vertices from their coordinate
    # derivatives, then compare with the charge Ward identity above.
    raw=[mp.matrix(6,6) for _ in range(8)]
    sqrt2=mp.sqrt(2)
    raw[0][3,3]=delta*tree.ld/sqrt2
    raw[0][4,0]=raw[0][5,1]=delta/sqrt2
    raw[1][3,3]=mp.j*delta*tree.ld/sqrt2
    raw[1][4,0]=raw[1][5,1]=-mp.j*delta/sqrt2
    raw[4][3,4]=-delta/sqrt2;raw[5][3,4]=-mp.j*delta/sqrt2
    raw[6][3,5]=-delta/sqrt2;raw[7][3,5]=-mp.j*delta/sqrt2
    phase=mp.diag([1,mp.j,1,1,1,mp.j])
    ward_res=mp.mpf(0)
    for r in range(2):
        A=sum((gold[j,r]*phase.H*raw[j]*phase for j in range(8)),mp.matrix(6,6))
        a,b,QL,QR=charges[r]
        ward_res=max(ward_res,maxabs(A-mp.j*(QL*M-M*QR)/mp.sqrt(mv2[r])))
    # Reuse the already audited scalar masses/modes; replace only the two
    # global Goldstones by these correctly mixed finite-gauge Goldstones.
    D,ys,v,sm,classes,old=singlet_model(dps,delta)
    scalar_m2=[mp.mpf(125)**2,
               mp.mpf(xi_weak)*(tree.g2**2+tree.gy**2)*v*v/4,
               mp.mpf(xi_weak)*tree.g2**2*v*v/4,
               mp.mpf(xi_weak)*tree.g2**2*v*v/4]
    kept=ys[:4]
    for i in range(4,len(ys)):
        if sm[classes[i]]:
            kept.append(ys[i]);scalar_m2.append(sm[classes[i]])
    kept+=Ys;scalar_m2+=[mp.mpf(xi_new)*x for x in mv2]
    classes=[];sm=[]
    for x in scalar_m2:
        if x not in sm:sm.append(x)
        classes.append(sm.index(x))
    audit={'delta':delta,'gA':tree.ga,'gT':tree.gt,
           'new_new_kinetic_mixing':tree.K[1,2],
           'leading_hypercharge_new_mixing':[tree.K[0,1],tree.K[0,2]],
           'new_vector_mass_GeV':[mp.sqrt(x) for x in mv2],
           'new_Goldstone_mass_GeV':[mp.sqrt(mp.mpf(xi_new)*x) for x in mv2],
           'eaten_directions':directions,
           'Gamma_orthonormality_residual':maxabs(gold.T*gold-mp.eye(2)),
           'potential_Goldstone_null_residual':maxabs(hs*gold),
           'Rxi_Goldstone_eigen_residual':maxabs(mass2_scalar*gold-gold*mp.diag([mp.mpf(xi_new)*x for x in mv2])),
           'coordinate_derivative_vs_Ward_vertex_residual':ward_res,
           'finite_scalar_mass_squared':list(scalar_evals),
           'xi_new':mp.mpf(xi_new),'xi_weak':mp.mpf(xi_weak)}
    assert ward_res<mp.mpf('1e-60')
    return {'M':M,'md':md,'mu':mu,'RL':RL,'RR':RR,'V':V,'Z':Z,'v':v,
            'D':D,'y':kept,'scalar_m2':sm,'classes':classes,
            'charges':charges,'goldstone_y':Ys,'audit':audit}
