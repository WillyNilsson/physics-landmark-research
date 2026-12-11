#!/usr/bin/env python3
"""Deterministic checks for the round-003 measurement note.

These are finite matrix / symbolic checks, not a formal proof or a solution
of the universal measurement problem.  The accompanying note contains the
arguments that extend beyond the sampled dimensions and states.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import sympy as sp


ROOT = Path(__file__).resolve().parent
TOL = 3e-11
I2 = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Y = np.array([[0., -1j], [1j, 0.]])
Z = np.diag([1., -1.])


def maxerr(a, b):
    return float(np.max(np.abs(np.asarray(a) - np.asarray(b))))


def assert_close(a, b, label, rows):
    error = maxerr(a, b)
    assert error < TOL, (label, error)
    rows[label] = error


def symbolic_checks():
    x, y, z, eta, omega, g0 = sp.symbols(
        "x y z eta omega g0", real=True
    )
    rho = sp.Matrix([[1+z, x-sp.I*y], [x+sp.I*y, 1-z]])/2
    ex = sp.Matrix([[1, eta], [eta, 1]])/2
    zz = sp.diag(1, -1)
    gg = g0*sp.eye(2)-omega*zz/2
    aa = g0*ex-omega*zz/4
    defect = sp.simplify(sp.trace(aa*rho)
                         -sp.trace(ex*rho)*sp.trace(gg*rho))
    assert defect == omega*eta*x*z/4
    # Generalized eigenvalues of (A*, E), avoiding a symbolic square root.
    lam = sp.symbols("lambda", real=True)
    determinant = sp.factor((aa-lam*ex).det())
    expected = ((1-eta**2)*(g0-lam)**2-omega**2/4)/4
    assert sp.simplify(determinant-expected) == 0
    endpoint_squared = (1+x)**2*(1-x**2)
    assert sp.simplify(sp.diff(endpoint_squared, x).subs(x, sp.Rational(1,2))) == 0
    assert endpoint_squared.subs(x, sp.Rational(1,2)) == sp.Rational(27,16)
    return {
        "weighted_defect": str(defect),
        "generalized_eigenvalue_determinant": str(determinant),
        "sharp_endpoint_max_squared": "27/16",
    }


def construction(n, rng):
    """Independent input S, excited reference R, sine work state W."""
    dimw = n+1
    dim = 4*dimw
    omega = 1.7
    c = np.sqrt(2/(n+1))*np.sin(np.pi*np.arange(1,n+1)/(n+1))
    w = np.zeros(dimw)
    w[:n] = c
    eta = float(np.dot(c[:-1], c[1:]))
    mu = omega*(n-1)/2
    g0 = mu+1.5*omega
    hdiag = np.array([omega*(s+r+k)
                     for s in range(2) for r in range(2) for k in range(dimw)])
    h = np.diag(hdiag)

    def ind(s, r, k):
        return (2*s+r)*dimw+k

    u = np.eye(dim)
    for k in range(n):
        a, b = ind(1,1,k), ind(1,0,k+1)
        u[a,a] = u[b,b] = 0
        u[a,b] = u[b,a] = 1
    vin = np.zeros((dim,2))
    for s in range(2):
        for k in range(dimw):
            vin[ind(s,1,k), s] = w[k]
    ksr = np.zeros((4,4))
    ksr[1,2] = ksr[2,1] = 1
    psr = np.diag([0.,1.,1.,0.])
    plus = np.kron((psr+ksr)/2,np.eye(dimw))
    minus = np.kron((psr-ksr)/2,np.eye(dimw))
    pzero = np.eye(dim)-plus-minus
    ms = [plus@u@vin, minus@u@vin]
    g = g0*I2-omega*Z/2
    errors = {}
    assert_close(c@c,1,"work_normalization",errors)
    assert_close(eta,np.cos(np.pi/(n+1)),"sine_visibility",errors)
    assert_close(u.T@u,np.eye(dim),"gate_unitarity",errors)
    assert_close(u@h,h@u,"gate_energy_commutator",errors)
    assert_close(plus@h,h@plus,"readout_energy_commutator",errors)
    assert_close(vin.T@h@vin,g,"initial_energy",errors)
    assert_close(pzero@u@vin,0,"unused_readout_branch",errors)
    assert_close(sum(m.T@m for m in ms),I2,"instrument_trace_preservation",errors)
    assert_close(minus@ms[0],0,"relational_repeatability_plus",errors)
    assert_close(plus@ms[1],0,"relational_repeatability_minus",errors)
    a_sum = np.zeros((2,2))
    maximum_sampled = 0.
    four_state_values = []
    for sign,m in zip([1,-1],ms):
        e = (I2+sign*eta*X)/2
        a = g0*e-omega*Z/4
        assert_close(m.T@m,e,f"effect_{sign}",errors)
        assert_close(m.T@h@m,a,f"energy_effect_{sign}",errors)
        a_sum += m.T@h@m
        if eta < 1:
            evals, evects = np.linalg.eigh(e)
            einv = evects@np.diag(evals**-.5)@evects.T
            compressed = np.linalg.eigvalsh(einv@a@einv)
            expected = g0+np.array([-1,1])*omega/(2*np.sqrt(1-eta**2))
            assert_close(compressed,expected,f"conditional_compression_{sign}",errors)
        for _ in range(200):
            bloch = rng.normal(size=3)
            bloch /= np.linalg.norm(bloch)
            bloch *= rng.random()**(1/3)
            rho = (I2+bloch[0]*X+bloch[1]*Y+bloch[2]*Z)/2
            p = np.trace(e@rho).real
            f = np.trace(a@rho).real-p*np.trace(g@rho).real
            expected_f = sign*omega*eta*bloch[0]*bloch[2]/4
            assert_close(f,expected_f,f"random_identity_{sign}_{_}",errors)
            maximum_sampled = max(maximum_sampled, abs(f))
        for sx in [-1,1]:
            for sz in [-1,1]:
                rho=(I2+(sx*X+sz*Z)/np.sqrt(2))/2
                f=np.trace(a@rho)-np.trace(e@rho)*np.trace(g@rho)
                assert_close(f,sign*sx*sz*omega*eta/8,
                             f"four_state_{sign}_{sx}_{sz}",errors)
                four_state_values.append(float(f))
    assert_close(a_sum,g,"ensemble_mean_energy",errors)
    # Check every spectral projector, not only the energy expectation.
    spectral_error = 0.
    for level in range(n+3):
        spec = np.diag(np.isclose(hdiag,omega*level).astype(float))
        lhs = sum(m.T@spec@m for m in ms)
        rhs = vin.T@spec@vin
        spectral_error=max(spectral_error,maxerr(lhs,rhs))
    assert spectral_error < TOL
    return {
        "work_support_size": n,
        "hilbert_dimension": dim,
        "omega": omega,
        "visibility": eta,
        "weighted_minimax": omega*eta/8,
        "four_state_defects": four_state_values,
        "random_state_maximum": maximum_sampled,
        "full_spectral_conservation_error": spectral_error,
        "largest_matrix_error": max(errors.values()),
        "required_spectral_span": omega/np.sqrt(1-eta**2),
        "reachable_spectral_span": n*omega,
        "checks": len(errors)+1,
    }


def local_commutant_check(length=5):
    """Proper-prefix local commutant for an explicitly interacting chain."""
    paulis=[I2,X,Y,Z]
    def embed(single,site):
        ans=np.array([[1.]])
        for j in range(length):
            ans=np.kron(ans,single if j==site else I2)
        return ans
    xs=[embed(X,j) for j in range(length)]
    zs=[embed(Z,j) for j in range(length)]
    h=sum((1+.13*j)*xs[j]+(.17+.11*j)*zs[j]
          for j in range(length))
    h+=sum((.8+.19*j)*zs[j]@zs[j+1] for j in range(length-1))
    results=[]
    import itertools
    for support in range(1,length):
        columns=[]
        for word in itertools.product(range(4),repeat=support):
            op=np.array([[1.]])
            for j in word:
                op=np.kron(op,paulis[j])
            op=np.kron(op,np.eye(2**(length-support)))
            columns.append((op@h-h@op).reshape(-1))
        mat=np.column_stack(columns)
        sv=np.linalg.svd(mat,compute_uv=False)
        kernel=int(np.sum(sv<1e-10))
        assert kernel==1, (support,kernel)
        results.append({"support_sites":support,"operator_basis_size":4**support,
                        "commuting_subspace_dimension":kernel,
                        "smallest_nonzero_singular_value":float(sv[-2])})
    return results


def nonhermitian_mean_energy_escape():
    h=np.diag([0.,1.,2.])
    l0=np.zeros((3,3)); l0[0,1]=1
    l2=np.zeros((3,3)); l2[2,1]=1
    def dual(a):
        return sum(l.T@a@l-(l.T@l@a+a@l.T@l)/2 for l in [l0,l2])
    assert maxerr(dual(h),0)<TOL
    assert maxerr(dual(h@h),np.diag([0.,2.,0.]))<TOL
    return {"energy_drift":dual(h).tolist(),
            "energy_second_moment_drift":dual(h@h).tolist()}


def finite_clock_model():
    """Three sampled momentum sectors; full interaction energy is included.

    Momentum discretization checks the commuting algebra only. Asymptotic
    spatial separation of a continuum pointer is proved in the note.
    """
    n=3
    dimw=n+1
    dim=4*dimw
    omega=1.7
    c=np.sqrt(2/(n+1))*np.sin(np.pi*np.arange(1,n+1)/(n+1))
    eta=float(c[:-1]@c[1:])
    h0=np.diag([omega*(s+r+k)
                for s in range(2) for r in range(2) for k in range(dimw)])
    def ind(s,r,k):
        return (2*s+r)*dimw+k
    u=np.eye(dim)
    for k in range(n):
        a,b=ind(1,1,k),ind(1,0,k+1)
        u[a,a]=u[b,b]=0
        u[a,b]=u[b,a]=1
    vin=np.zeros((dim,2))
    for s in range(2):
        for k in range(n):
            vin[ind(s,1,k),s]=c[k]
    ksr=np.zeros((4,4)); ksr[1,2]=ksr[2,1]=1
    psr=np.diag([0.,1.,1.,0.])
    kout=np.kron(ksr,np.eye(dimw))
    pout=np.kron(psr,np.eye(dimw))
    k0=u.T@kout@u
    cgate=np.block([[np.eye(dim),np.zeros((dim,dim))],
                   [np.zeros((dim,dim)),u]])
    pc=np.diag([-.3,0.,.3])
    chi=np.ones((3,1))/np.sqrt(3)
    mass,kappa,frequency=1.2,.8,.4  # hbar=1 for this check
    ihc=np.eye(2*dim)
    ip=np.eye(3)
    fullc=np.kron(cgate,ip)
    hbase=np.kron(np.kron(I2,h0)+frequency*np.kron(X,np.eye(dim)),ip)
    hbase+=np.kron(ihc,pc@pc/(2*mass))
    hbase+=kappa*np.kron(np.kron(I2,k0),pc)
    hall=fullc@hbase@fullc.T
    lall=fullc@np.kron(np.kron(I2,k0),ip)@fullc.T
    initial=np.kron(np.vstack([vin,np.zeros_like(vin)]),chi)
    ptrmean=float((chi.T@pc@pc@chi/(2*mass)).item())
    g0=(n+2)*omega/2+ptrmean
    errors={}
    assert_close(fullc@initial,initial,"exact_product_input",errors)
    assert_close(hall@lall,lall@hall,"full_H_noise_commutation",errors)
    assert_close(initial.T@hall@initial,g0*I2-omega*Z/2,
                 "full_initial_mean_including_interactions",errors)
    projectors=[]
    for sign in [1,-1]:
        pre=u.T@((pout+sign*kout)/2)@u
        proj=fullc@np.kron(np.kron(I2,pre),ip)@fullc.T
        projectors.append(proj)
        e=(I2+sign*eta*X)/2
        assert_close(initial.T@proj@initial,e,f"born_effect_{sign}",errors)
        assert_close(initial.T@proj@hall@proj@initial,g0*e-omega*Z/4,
                     f"full_conditional_energy_effect_{sign}",errors)
    projectors.append(np.eye(hall.shape[0])-sum(projectors))
    assert_close(projectors[-1]@initial,0,"unused_zero_noise_sector",errors)
    vals,vecs=np.linalg.eigh(hall)
    used=np.zeros(len(vals),dtype=bool)
    spectral_error=0.
    group_count=0
    for index,value in enumerate(vals):
        if used[index]:
            continue
        group=np.abs(vals-value)<1e-8
        used[group]=True
        spec=vecs[:,group]@vecs[:,group].T
        post=sum(q@spec@q for q in projectors)
        spectral_error=max(spectral_error,maxerr(post,spec))
        group_count+=1
    assert spectral_error<TOL, spectral_error
    # Exact half-period clock transfer for the full interacting Hamiltonian.
    t=np.pi/(2*frequency)
    evolution=(vecs*np.exp(-1j*vals*t))@vecs.T
    output=evolution@initial
    clock_zero=output[:dim*3,:]
    assert_close(clock_zero,0,"clock_half_period_transfer",errors)
    bound=float(np.min(np.diag(h0))-frequency-mass*kappa*kappa/2)
    assert float(vals[0])>=bound-TOL
    return {"status":"passed","hilbert_dimension":hall.shape[0],
            "pointer_momenta":np.diag(pc).tolist(),
            "full_energy_spectral_groups":group_count,
            "spectral_conservation_error":spectral_error,
            "maximum_matrix_error":max(errors.values()),
            "analytic_energy_lower_bound":bound,
            "finite_matrix_minimum_energy":float(vals[0]),
            "checks":len(errors)+2}


def main():
    rng=np.random.default_rng(20261211)
    result={"status":"all checks passed",
            "scope":"finite/symbolic verification; no universal-collapse claim",
            "symbolic":symbolic_checks(),
            "ordinary_input_construction":[construction(n,rng) for n in [1,2,3,5,8,12]],
            "local_commutant":local_commutant_check(),
            "nonhermitian_escape":nonhermitian_mean_energy_escape(),
            "finite_clock_model":finite_clock_model()}
    target=ROOT/"RESULTS.json"
    target.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"status":result["status"],"result_file":target.name,
                      "construction_sizes":len(result["ordinary_input_construction"]),
                      "local_support_sizes":len(result["local_commutant"]),
                      "maximum_construction_error":max(v["largest_matrix_error"] for v in result["ordinary_input_construction"])},indent=2))


if __name__=="__main__":
    main()
