"""Exact checks for PC-308 energy/outcome analysis (research round 002).

No numerical stochastic simulation or claimed foundational solution. SymPy
checks finite-dimensional identities; the note supplies the general proofs.
"""
from pathlib import Path
import json
import sympy as s

HERE = Path(__file__).resolve().parent
I2 = s.eye(2)
X = s.Matrix([[0, 1], [1, 0]])
Y = s.Matrix([[0, -s.I], [s.I, 0]])
Z = s.diag(1, -1)
x, y, z = s.symbols("x y z", real=True)
rho = (I2 + x*X + y*Y + z*Z) / 2
def tr(a):
    return s.simplify(s.trace(a))
def zero(a):
    return all(s.simplify(v) == 0 for v in a)

# Four pure input states eliminate every unknown affine output-energy term.
a0, ax, ay, az, ea, omega, eta = s.symbols("a0 ax ay az ea omega eta", real=True)
effect = (I2 + eta*X) / 2
output_energy = a0*I2 + ax*X + ay*Y + az*Z
signed_defect = 0
four_probabilities = []
for sx in (-1, 1):
    for sz in (-1, 1):
        r = (I2 + sx*X/s.sqrt(2) + sz*Z/s.sqrt(2)) / 2
        assert zero(r*r-r)
        p = tr(effect*r)
        defect = tr(output_energy*r) - p*(ea + omega*tr(Z*r)/2)
        signed_defect += sx*sz*defect
        four_probabilities.append(p)
assert s.simplify(signed_defect + omega*eta/2) == 0
assert s.simplify(sum(four_probabilities)-2) == 0

# Product-input uniform battery from round 001: retain total energy, including
# the battery, in every conditional output. No approximation is used.
battery_checks = []
for M in (1, 2, 4, 8):
    d = M+1
    R = s.zeros(d)
    for n in range(M):
        R[n+1, n] = 1
    lower = s.Matrix([[0, 0], [1, 0]])
    K = s.kronecker_product(lower, R) + s.kronecker_product(lower.T, R.T)
    H = s.kronecker_product(Z/2, s.eye(d)) + s.kronecker_product(I2, s.diag(*range(d)))
    assert zero(K*H-H*K)
    projectors = [(K*K+K)/2, (K*K-K)/2, s.eye(2*d)-K*K]
    initial = s.kronecker_product(rho, s.ones(d)/d)
    expected_probabilities = [s.Rational(M, d)*(1+x)/2, s.Rational(M, d)*(1-x)/2, s.Rational(1, d)]
    expected_final_energies = [s.Rational(M, 2), s.Rational(M, 2), s.Rational(M, 2)+s.Rational(M+1, 2)*z]
    energy_sum = 0
    for P, ep, ee in zip(projectors, expected_probabilities, expected_final_energies):
        out = P*initial*P
        p = tr(out)
        moment = tr(H*out)
        assert s.simplify(p-ep) == 0
        assert s.simplify(moment-p*ee) == 0
        energy_sum += moment
    assert s.simplify(energy_sum - (s.Rational(M, 2)+z/2)) == 0
    variance_jump = s.Rational(M, d)*z*z/4 + s.Rational(1, d)*M*M*z*z/4
    assert s.simplify(variance_jump - M*z*z/4) == 0
    battery_checks.append({"M": M, "all_exact_identities": True})

# Correlated preparation: a logical qubit is encoded in resonant pairs.
# H_S has energies 0,1. c_n is uniform for these checks, n=1,...,M.
encoded_checks = []
for M in (2, 3, 5):
    d = M+1
    V = s.zeros(2*d, 2)
    K = s.zeros(2*d)
    for n in range(1, M+1):
        V[n, 0] = 1/s.sqrt(M)
        V[d+n-1, 1] = 1/s.sqrt(M)
        K[n, d+n-1] = K[d+n-1, n] = 1
    H = s.kronecker_product(s.diag(0, 1), s.eye(d)) + s.kronecker_product(I2, s.diag(*range(d)))
    assert zero(V.T*V-I2)
    assert zero(K*V-V*X)
    assert zero(H*K-K*H)
    encoded = V*rho*V.T
    reduced = s.Matrix(2, 2, lambda i, j: sum(encoded[i*d+n,j*d+n] for n in range(d)))
    expected = s.Matrix([[rho[0,0], s.Rational(M-1,M)*rho[0,1]], [s.Rational(M-1,M)*rho[1,0],rho[1,1]]])
    assert zero(reduced-expected)
    for sign in (-1, 1):
        P = (K*K+sign*K)/2
        Q = (I2+sign*X)/2
        assert zero(V.T*P*V-Q)
        assert zero(P*P-P)
        for power in range(5):
            moment = sum(s.Integer(n)**power for n in range(1,M+1))/M
            assert zero(V.T*P*(H**power)*P*V-moment*Q)
    encoded_checks.append({"M": M, "system_visibility": str(s.Rational(M-1,M)), "moments_0_through_4_exact": True})

# Include a pointer's kinetic energy AND its interaction energy. A symmetric
# momentum grid is an exact algebra check of the parity argument, not a
# finite-dimensional representation of the canonical position operator.
M = 3
d = M+1
V = s.zeros(2*d,2)
K = s.zeros(2*d)
for n in range(1,M+1):
    V[n,0] = V[d+n-1,1] = 1/s.sqrt(M)
    K[n,d+n-1] = K[d+n-1,n] = 1
Hsr = s.kronecker_product(s.diag(0,1),s.eye(d))+s.kronecker_product(I2,s.diag(*range(d)))
momentum = s.diag(-1,0,1)
phi = s.Matrix([s.Rational(1,2),1/s.sqrt(2),s.Rational(1,2)])
mass, coupling = s.Rational(2), s.Rational(3,2)
Htotal = s.kronecker_product(Hsr,s.eye(3)) + s.kronecker_product(s.eye(2*d),momentum**2/(2*mass)) + coupling*s.kronecker_product(K,momentum)
Ktotal = s.kronecker_product(K,s.eye(3))
W = s.kronecker_product(V,phi)
assert zero(Ktotal*Htotal-Htotal*Ktotal)
assert zero(W.T.conjugate()*W-I2)
pointer_moments = []
Hpower = s.eye(6*d)
for power in range(7):
    F = s.simplify(W.T.conjugate()*Hpower*W)
    assert zero(F-F[0,0]*I2)
    pointer_moments.append(str(F[0,0]))
    Hpower = Hpower*Htotal

# The same finite collision has an uninformative random-unitary and an
# informative weak-measurement decomposition.
c, sn = s.Rational(3,5), s.Rational(4,5)
random_kraus = [c*I2, sn*X]
informative_kraus = [(c*I2+sn*X)/s.sqrt(2),(c*I2-sn*X)/s.sqrt(2)]
channel_a = sum((A*rho*A.T.conjugate() for A in random_kraus),s.zeros(2))
channel_b = sum((A*rho*A.T.conjugate() for A in informative_kraus),s.zeros(2))
assert zero(channel_a-channel_b)
assert zero(sum((A.T.conjugate()*A for A in informative_kraus),s.zeros(2))-I2)
assert [tr(A*rho*A.T.conjugate()) for A in random_kraus] == [s.Rational(9,25),s.Rational(16,25)]

# Parent-proposed factor-width-three realization of the five-cycle optimizer.
sqrt5 = s.sqrt(5)
golden = (1+sqrt5)/2
u = s.Matrix([1,golden,1,0,0])
v = s.Matrix([1,1,0,-1/golden,0])
beta = s.simplify(1/(5*((2/golden)*(2+golden**2)+(2+golden**-2))))
alpha = s.simplify(2*beta/golden)
def cyclic(a,k):
    return s.Matrix([a[(j-k)%5] for j in range(5)])
Csource = s.zeros(5)
for k in range(5):
    uk, vk = cyclic(u,k), cyclic(v,k)
    Csource += alpha*(uk*uk.T)+beta*(vk*vk.T)
A5 = s.Matrix(5,5,lambda i,j: int((i-j)%5 in (1,4)))
Cstar = s.eye(5)/5+(sqrt5-1)*A5/10
assert zero(Csource-Cstar)
assert alpha > 0 and beta > 0

result = {
    "scope": "Exact finite model checks; no full PC-308 solution",
    "four_state_signed_defect": str(s.simplify(signed_defect)),
    "unnormalized_defect_lower_bound": "abs(omega*eta)/8",
    "conditional_defect_lower_bound": "abs(omega*eta)/4",
    "product_battery": battery_checks,
    "product_battery_energy_jumps": {"conclusive": "-z/2", "abort": "M*z/2", "abort_probability": "1/(M+1)", "mean": "0", "variance": "M*z^2/4"},
    "correlated_preparation": encoded_checks,
    "pointer_total_energy_moments_0_through_6": pointer_moments,
    "collision_decompositions_same_channel": True,
    "c5_three_site_source_alpha": str(alpha),
    "c5_three_site_source_beta": str(beta),
    "c5_source_identity_exact": True,
    "all_assertions_passed": True,
}
(HERE/"energy_outcome_results.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
