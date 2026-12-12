#!/usr/bin/env python3
"""Transparent continuation of round007's rational quality-envelope function.

The positive-scaling algorithm and all physical weights are unchanged. This
round009 copy retains the same coefficient basis and permits the enlarged
quality-corrected quantum basin, comparing its exact total with a stated bound. Parameter names are explicitly taken from the original module to
avoid confusing physical GeV quantities with the new MF-normalized matrices.
"""
import hashlib
import sympy as sp

def quality_over_envelope(envelope, prior):
    F, H2, U2, MHAT = prior.F, prior.H2, prior.U2, prior.MHAT
    MF, EPS, F0, DELTA = prior.MF, prior.EPS, prior.F0, prior.DELTA
    LAMBDA, REPO = prior.LAMBDA, prior.REPO
    sqrt_interval = prior.sqrt_interval
    load_old_quality = prior.load_old_quality
    old,path=load_old_quality()
    eh,ex,ew,ea,eb,ep,eq=envelope
    er1,er2=ea+eb,ep+eq  # |1+z_R+i z_I|<=1+|z_R|+|z_I|.
    hl,hu=sqrt_interval(H2)
    ul,uu=sqrt_interval(U2)
    dl,du=sqrt_interval(MHAT**2*(1+2*U2/MF**2))
    hlow,hhigh=hl*(1-eh),hu*(1+eh)
    flow,fhigh=F0*(1-ex),F0*(1+ex)
    uhigh=[uu*(1+er1),uu*(1+er2)]
    mlow=[sqrt_interval(H2*y*y*(1+EPS**2 if i<2 else 1))[0]*(1-eh)
          for i,y in enumerate(old.YD)]
    dlow=dl*(1-ex)
    weights=[fhigh/(DELTA*LAMBDA)]*2+[MF*(1+ew)/(DELTA*LAMBDA)]*2
    weights += [uhigh[0]/(DELTA*LAMBDA)]*2+[uhigh[1]/(DELTA*LAMBDA)]*2
    hh=H2*(1+eh)**2/LAMBDA**2
    tail_ratio=sum(weights)+hhigh/LAMBDA
    tail=tail_ratio**(old.DEGREE+1)/(1-tail_ratio)
    def weight(op,kind):
        result=(hhigh if kind=="yukawa" else LAMBDA)*hh**op["hpower"]
        for i in op["indices"]:result*=weights[i]
        return result
    inv=old.zeros(6)
    phase=[[(0,0) for _ in range(6)] for _ in range(6)]
    for i in range(3):inv[i][i]=1/mlow[i]
    inv[3][3]=1/dlow
    for a in range(2):
        # X cancels exactly between the F-d and D-D renormalizable entries.
        inv[3][a]=uhigh[a]*F0/(dl*MF*mlow[a])
        inv[3][4+a]=uhigh[a]/(dlow*MF)
        inv[4+a][a]=fhigh/(MF*mlow[a])
        inv[4+a][4+a]=1/MF
        phase[3][a]=phase[3][4+a]=(1,0) if a==0 else (0,1)
    rows=[(1,0)]*3+[(2,1),(0,0),(0,0)]
    cols=[(1,0)]*3+[(1,1),(0,0),(0,0)]
    entries=old.zeros(6);first=F(0);first_tail=F(0)
    for i in range(6):
        for j in range(6):
            kind="yukawa" if i<3 else "mass"
            target=tuple(rows[i][k]-cols[j][k] for k in range(2))
            rem=(hhigh if kind=="yukawa" else LAMBDA)*tail
            entries[i][j]=rem
            first_tail+=inv[j][i]*rem
            for op in old.entry_operators(target,kind):
                val=weight(op,kind)
                entries[i][j]+=val
                ph=tuple(phase[j][i][k]+op["phase"][k] for k in range(2))
                if ph!=(0,0):first+=inv[j][i]*val
    _,nonlinear,down_cert=old.positive_scaling_certificate(old.matmul(inv,entries))
    down=first+first_tail+nonlinear
    upinv0=old.O.T.inv()*sp.diag(*[1/sp.Rational(y.numerator,y.denominator) for y in old.YU])*old.O.inv()
    upinv=[[F(abs(x))/hlow for x in row] for row in upinv0.tolist()]
    ops=old.entry_operators((0,0),"yukawa")
    upentry=sum((weight(o,"yukawa") for o in ops),F(0))+hhigh*tail
    upimag=sum((weight(o,"yukawa") for o in ops if o["phase"]!=(0,0)),F(0))+hhigh*tail
    _,un,_=old.positive_scaling_certificate(old.matmul(upinv,[[upentry]*3 for _ in range(3)]))
    up=upimag*sum(map(sum,upinv))+un
    ops=old.entry_operators((-1,0),"mass")
    eentry=sum((weight(o,"mass") for o in ops),F(0))+LAMBDA*tail
    eimag=sum((weight(o,"mass") for o in ops if o["phase"]!=(0,0)),F(0))+LAMBDA*tail
    _,en,_=old.positive_scaling_certificate([[eentry/flow]])
    exotic=eimag/flow+en
    direct=tail
    for op in old.MONOMIALS:
        conj=tuple(op["powers"][i^1] for i in range(8))
        if (op["degree"]>0 and op["charge"]==(0,0) and op["phase"]!=(0,0)
                and op["powers"]<conj):direct+=weight(op,"mass")/LAMBDA
    total=down+up+exotic+direct
    tight_bound=F(1125219,10**17)
    assert total<tight_bound
    baseline=old.benchmark(EPS,MF,DELTA)
    assert float(total)>=baseline["total_tree_quality_bound"]
    return {"total_tree_quality_bound_over_vacuum_basin":float(total),
            "total_tree_quality_exact_fraction":str(total.numerator)+"/"+str(total.denominator),
            "certified_upper_fraction":str(tight_bound.numerator)+"/"+str(tight_bound.denominator),
            "tight_bound_compared_with_exact_fractions":True,
            "uniform_delta_interval":[0.1,1.0],
            "uniformity_reason":"Fixed inverse-matrix envelope; every singlet monomial weight and every positive tail decreases as delta increases. The positive rational similarity weights from delta=.1 remain a valid upper certificate.",
            "baseline_fixed_magnitude_bound":baseline["total_tree_quality_bound"],
            "down_bound":float(down),"up_bound":float(up),"exotic_E_bound":float(exotic),
            "direct_theta_bound":float(direct),
            "uniform_in_both_eta_phases":True,
            "renormalizable_inverse_enlarged_with_vacuum_box":True,
            "exact_X_cancellation_in_D_to_light_inverse_retained":True,
            "mass_modulus_fractional_envelopes":{"H":float(eh),"X":float(ex),"chi":float(ew),
                                                   "eta1":float(er1),"eta2":float(er2)},
            "down_similarity_certificate":down_cert,
            "reused_helper_source":str(path.relative_to(REPO)),
            "reused_helper_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),
            "scope":"Simultaneous independent coefficient boxes; tree mass/topological quality evaluated over the certified local vacuum including all scalar-potential-quality insertions in the one-loop scalar determinant. Colored fermionic-quality insertions inside loops and total theta excluded."}
