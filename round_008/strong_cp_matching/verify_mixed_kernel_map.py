#!/usr/bin/env python3
"""Independent nonzero-coefficient check of Weyl-to-Frechet contraction map.

Uses the same E convention as MIXED_NESTED_ZERO.md:
E_ab = Im(conj(V_ia) V_ib).
"""
from __future__ import annotations
import itertools,json
from pathlib import Path
import mpmath as mp
from compute_singlet_mass_phase import singlet_model,mixed_coefficients
from compute_gaugeless_mass_phase import _prev,Masters,maxabs
from verify_gaugeless_mass_phase import strings
HERE=Path(__file__).resolve().parent


def main():
    D,y,v,sm,classes,audit=singlet_model(85)
    co=mixed_coefficients(D,y,classes)
    _,md,mu,O,R,S,V,Z,Yh,Vref,N,vev=_prev.parameters()
    dd=mp.diag(md);dinv=mp.diag([1/m for m in md])
    # Sum J only over exactly degenerate scalar modes; this is essential for
    # the two global Goldstones and does not change unequal scalar kernels.
    Cs=[a[3:9,12:18].conjugate() for a in y[4:]]
    groupJ={x:mp.matrix(6,6) for x in set(classes[4:])}
    for i,C in enumerate(Cs,start=4):groupJ[classes[i]]+=C*dinv*C*dd
    errors={t:mp.mpf(0) for t in ['V1','V2','V4']}
    actualmax=errors.copy();count=0
    for x,J in groupJ.items():
        for i in range(3):
            E=mp.matrix([[mp.im(mp.conj(V[i,a])*V[i,b]) for b in range(6)] for a in range(6)])
            for a,b in itertools.product(range(6),repeat=2):
                L=J[a,b]*E[b,a]+J[b,a]*E[a,b]
                LH=md[a]**2*J[a,b]*E[b,a]+md[b]**2*J[b,a]*E[a,b]
                pred={'V1':2*mu[i]**2/v**2*L,
                      'V2':-2/v**2*(LH+mu[i]**2*L),
                      'V4':2*mu[i]**2/v**2*LH}
                for t in errors:
                    actual=mp.im(co.get((t,(x,a+3,b+3,i,1)),0)+co.get((t,(x,b+3,a+3,i,1)),0))
                    errors[t]=max(errors[t],abs(actual-pred[t]))
                    actualmax[t]=max(actualmax[t],abs(actual))
                    count+=1
    assert max(errors.values())<mp.mpf('1e-65')
    assert actualmax['V2']>mp.mpf('1e-12')
    # When the charged scalar is outside and the new scalar is inside,
    # the external up sum yields real Z. These internal N labels are down.
    reverse=max(abs(mp.im(c)) for (t,k),c in co.items() if t.startswith('V') and k[3]>=3)
    assert reverse<mp.mpf('1e-65')
    # Full one-loop determinant-product support, keeping its actual kernels.
    ms=Masters(mp.mpf(100000)**2)
    Anew=mp.matrix(6,6)
    for i,C in enumerate(Cs,start=4):
        Anew-=C*mp.diag([m*ms.B(m*m,sm[classes[i]]) for m in md])*C*dinv
    Ach=2/v**2*V.H*mp.diag([m*m*ms.B(m*m,0) for m in mu])*V
    zleft=maxabs(Z*Anew)
    supported=maxabs(Ach-Z*Ach*Z)
    zero_product=maxabs(Ach*Anew)
    assert max(zleft,supported,zero_product)<mp.mpf('1e-65')
    r={'status':'Nonzero symmetric Weyl coefficient arrays independently match the Frechet contraction map for every singlet mass class and up mass',
       'E_convention':'E_ab=Im(conj(V_i,a) V_i,b), matching ../strong_cp_quantum_vacuum/MIXED_NESTED_ZERO.md',
       'predicted_contractions':{'V1':'+2 mu_i^2/v^2 Tr[J Df_H(E)]','V2':'-2/v^2 Tr[(H+mu_i^2 I)J Df_H(E)]','V4':'+2 mu_i^2/v^2 Tr[H J Df_H(E)]'},
       'component_comparisons':count,
       'maximum_nonzero_symmetric_CP_coefficient':actualmax,
       'maximum_component_discrepancy':errors,
       'reversed_nesting_CP_coefficient_maximum':reverse,
       'one_loop_support_residuals':{'Z_Anew':zleft,'Ach_minus_Z_Ach_Z':supported,'Ach_Anew':zero_product},
       'scope':'Independent numerical check of the coefficient map, including nonzero entries. The exact arbitrary-coupling symbolic map and polynomial/Frechet zero proof are in the separate peer certificate.',
       'all_checks_passed':True}
    (HERE/'mixed_kernel_map_results.json').write_text(json.dumps(strings(r),indent=2)+'\n')
    print(json.dumps(strings(r),indent=2))


if __name__=='__main__':main()
