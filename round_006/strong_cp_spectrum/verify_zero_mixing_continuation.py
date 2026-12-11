#!/usr/bin/env python3
"""One complete alternate baseline plus exact one-loop dilation identity.

The alternate renormalized boundary is K_YA=K_YT=0, K_AT=.01 at mu=MF.
This does not claim zero kinetic mixing is preserved by renormalization group
evolution, nor a pole spectrum, global minimum, or bound on the strong angle.
"""
from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp

from compute_spectrum import (Model, derivatives, gauge_and_CP_checks,
                              richardson, spectral_derivatives)

HERE = Path(__file__).resolve().parent
mp.mp.dps = 55


class ZeroMixingModel(Model):
    def __init__(self, delta="1"):
        super().__init__()
        self.delta = d = mp.mpf(delta)
        assert 0 < d <= 1
        self.f /= d
        self.w /= d
        self.u /= d
        self.lam *= d*d
        self.ld *= d
        self.le *= d
        self.ga *= d
        self.gt *= d
        self.K[0, 1] = self.K[1, 0] = 0
        self.K[0, 2] = self.K[2, 0] = 0
        diag = mp.diag([1/self.gy, 1/self.ga, 1/self.gt])
        self.Z = diag*self.K*diag
        ev, U = mp.eigsy(self.Z)
        assert min(ev) > 0
        self.C = U*mp.diag([1/mp.sqrt(x) for x in ev])*U.T
        self.generators = self.make_generators()
        for i in range(4, 12):
            self.point[i] /= d
        self.cache.clear()

    def squared_mass_matrices(self, p):
        result = super().squared_mass_matrices(p)
        # All new scalar Yukawas, including the two originally unit ones,
        # must scale. The inherited E and D entries already use scaled le,ld.
        z = sum(p[i]**2 for i in range(4))/2
        X = (p[4]+mp.j*p[5])/mp.sqrt(2)
        eta = [(p[8]+mp.j*p[9])/mp.sqrt(2),
               (p[10]+mp.j*p[11])/mp.sqrt(2)]
        M = mp.matrix(6)
        for i in range(3):
            M[i, i] = self.yd[i]*mp.sqrt(z)
        M[3, 3] = self.ld*X
        M[3, 4], M[3, 5] = [-self.delta*x for x in eta]
        M[4, 0] = M[5, 1] = self.delta*mp.conj(X)
        M[4, 4] = M[5, 5] = 1
        result["down"] = M*M.H
        return result


def finite_curvature(model, grad, hess):
    HT = model.tree_hessian(model.point)
    H = HT+hess["total"]
    mass_ct = []
    for i, group in zip(model.even, model.radial_groups):
        dm2 = -grad["total"][i]/model.point[i]
        mass_ct.append(dm2)
        for j in group:
            H[j, j] += dm2
    dl = -(H[2, 2]-HT[2, 2])/(2*model.vsm**2)
    H[2, 2] += 2*dl*model.vsm**2
    return H, mass_ct, dl


def off_shell_identity(base):
    # One nontrivial deformation, checked at genuinely off-shell complex
    # backgrounds. The all-delta proof is the block algebra in the note.
    new = ZeroMixingModel(mp.mpf(2)/7)
    d = new.delta
    errors = []
    for sign in (-1, 1):
        q = base.point.copy()
        for i in range(12):
            q[i] += sign*mp.mpf(i+1)*mp.mpf("1e-7")
        qd = q.copy()
        for i in range(4, 12):
            qd[i] /= d
        matrices0 = base.squared_mass_matrices(q)
        matricesd = new.squared_mass_matrices(qd)
        err = max(mp.norm(matricesd[key]-matrices0[key]) for key in matrices0)
        gamma_err = mp.norm(new.gamma(qd)-base.gamma(q))
        loop_err = abs(new.loop_parts(qd)["total"]-base.loop_parts(q)["total"])
        assert max(err, gamma_err, loop_err) < mp.mpf("1e-45")
        errors.append({"mass_matrix_error_MF2":float(err),
                       "Gamma_error_MF":float(gamma_err),
                       "loop_potential_error_MF4":float(loop_err)})
    assert mp.norm(new.tree_hessian(new.point)-base.tree_hessian(base.point)) < mp.mpf("1e-45")
    return errors


def main():
    model = ZeroMixingModel()
    checks = gauge_and_CP_checks(model)
    off_shell = off_shell_identity(model)
    # Exactly one complete baseline: all sectors, both derivative methods.
    sg, sh = spectral_derivatives(model)
    a = derivatives(model, mp.mpf("1e-6"))
    b = derivatives(model, mp.mpf("5e-7"))
    ng, nh = richardson(a[0], b[0]), richardson(a[1], b[1])
    grad_error = mp.norm(sg["total"]-ng["total"])
    hess_error = mp.norm(sh["total"]-nh["total"])
    assert grad_error < mp.mpf("1e-15")
    assert hess_error < mp.mpf("1e-13")
    H, ct, dl = finite_curvature(model, sg, sh)
    HT = model.tree_hessian(model.point)
    vals, vecs = mp.eigsy(HT)
    ids = [i for i,x in enumerate(vals) if x>mp.mpf("1e-8")]
    assert len(ids) == 7
    R = mp.matrix(12, 7)
    for j,i in enumerate(ids):
        R[:,j] = vecs[:,i]
    invroot = mp.diag([1/mp.sqrt(vals[i]) for i in ids])
    rel = invroot*R.T*(H-HT)*R*invroot
    r = max(abs(x) for x in mp.eigsy(rel, eigvals_only=True))
    assert r < mp.mpf(".13")
    gauge_error = mp.norm(H*model.gamma(model.point))
    assert gauge_error < mp.mpf("1e-40")
    ev = list(mp.eigsy(H, eigvals_only=True))
    physical = [x for x in ev if abs(x)>mp.mpf("1e-8")]
    assert len(physical) == 7 and min(physical)>0
    # Verify the algebraic curvature formula at one delta using scaled loop
    # derivatives/finite terms. These are deduced from the off-shell identity;
    # no second loop spectrum is claimed to have been independently sampled.
    d = mp.mpf(2)/7
    D = mp.diag([1]*4+[d]*8)
    pure_s = HT.copy()
    for i in range(4):
        for j in range(12):
            pure_s[i,j] = pure_s[j,i] = 0
    candidate = D*H*D+(1-d*d)*pure_s
    new = ZeroMixingModel(d)
    gd = {name:D*g for name,g in sg.items()}
    hd = {name:D*h*D for name,h in sh.items()}
    derived, ctd, dld = finite_curvature(new, gd, hd)
    congruence_error = mp.norm(candidate-derived)
    assert congruence_error < mp.mpf("1e-45")
    assert abs(dld-dl) < mp.mpf("1e-45")
    assert abs(ctd[0]-ct[0]) < mp.mpf("1e-45")
    assert max(abs(ctd[i]-d*d*ct[i]) for i in range(1,5)) < mp.mpf("1e-45")

    result = {
        "status":"One complete alternate baseline plus exact all-delta one-loop local-stability theorem",
        "gauge":"background-field R_xi, xi=1",
        "scheme":"Same five finite tadpole and Higgs radial-curvature conditions as compute_spectrum.py",
        "alternate_boundary":"K_YA=K_YT=0, K_AT=.01, at mu=MF; zero mixing is not RG-invariant",
        "baseline_scalar_curvature_roots_GeV":[float(mp.sqrt(x)*model.scale) for x in physical],
        "baseline_relative_loop_Hessian_operator_norm":float(r),
        "baseline_normalized_lower_bound":float(1-r),
        "baseline_tadpole_mass_counterterms_GeV2":{
            label:float(value*model.scale**2)
            for label,value in zip(["H","X","chi","eta1","eta2"],ct)},
        "finite_Higgs_quartic_counterterm":float(dl),
        "gauge_zero_mode_residual_MF_units":float(gauge_error),
        "spectral_vs_potential_gradient_error_MF3":float(grad_error),
        "spectral_vs_potential_Hessian_error_MF2":float(hess_error),
        "baseline_checks":checks,
        "off_shell_identity_checks_delta_2_over_7":off_shell,
        "finite_condition_congruence_error_MF2":float(congruence_error),
        "matrix_identity":"Hcurv(delta)=Ddelta Hcurv(1) Ddelta +(1-delta^2) diag(0_H,Htree_s)",
        "all_delta_lower_bound":"Hcurv(delta)>=(1-r) Htree_H +(1-r*delta^2) Htree_s, r<.13",
        "valid_delta_range":"0<delta<=1",
        "scope":"Local, truncated one-loop curvature on the gauge quotient; no pole masses, RG/global stability or theta bound",
    }
    (HERE/"zero_mixing_continuation_results.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))


if __name__ == "__main__":
    main()
