"""Exact strong-zero-mode and source-coherence checks; not a new SZM proof.

The Ising edge mode is established prior art. This script checks the stated
dephasing/energy identities, independent-source comparison and local reading.
"""
from itertools import product
from pathlib import Path
import json
import sympy as s

HERE = Path(__file__).resolve().parent
I=s.eye(2); X=s.Matrix([[0,1],[1,0]]); Y=s.Matrix([[0,-s.I],[s.I,0]]); Z=s.diag(1,-1)
def tensor(factors):
    out=s.ones(1)
    for f in factors:
        out=s.kronecker_product(out,f)
    return out
def site(A,j,n):
    return tensor([A if k==j else I for k in range(n)])
def zero(A):
    return all(s.simplify(v)==0 for v in A)

q=s.Rational(1,2); J=s.Integer(1); h=q*J
checks=[]
for n in range(1,6):
    ident=s.eye(2**n)
    xs=[site(X,j,n) for j in range(n)]
    zs=[site(Z,j,n) for j in range(n)]
    H=-h*sum(xs,s.zeros(2**n))-J*sum((zs[j]*zs[j+1] for j in range(n-1)),s.zeros(2**n))
    gammas=[tensor([X if k<j else Z if k==j else I for k in range(n)]) for j in range(n)]
    last_even=tensor([X]*(n-1)+[Y])
    norm=s.sqrt((1-q*q)/(1-q**(2*n)))
    Psi=norm*sum((q**j*gammas[j] for j in range(n)),s.zeros(2**n))
    residual=2*J*norm*q**n
    assert zero(Psi*Psi-ident)
    assert zero(H*Psi-Psi*H-s.I*residual*last_even)
    energy_defect=s.simplify(Psi*H*Psi-H)
    assert zero(energy_defect*energy_defect-residual**2*ident)
    assert zero(Psi*zs[0]+zs[0]*Psi-2*norm*ident)
    Pplus=(ident+Psi)/2
    assert zero(Pplus*zs[0]*Pplus-norm*Pplus)
    # Independent Hermitian sources lose cancellations within the coherent sum.
    independent=s.zeros(2**n)
    for j in range(n):
        independent += norm**2*q**(2*j)*(gammas[j]*H*gammas[j]-H)
    xp=tensor([s.Matrix([1,1])/s.sqrt(2)]*n)
    rate=s.simplify((xp.T*independent*xp)[0])
    assert rate==2*h
    checks.append({"n":n,"q":str(q),"normalization":str(norm),"coherent_energy_defect_at_gamma_1":str(residual),"coherent_defect_numeric":float(residual),"independent_source_rate_in_X_product_state":str(rate),"local_Z1_error":str((1-norm)/2),"all_exact":True})

# A check of the local-commutant induction on a nonuniform open chain.
local_checks=[]
n=3
xs=[site(X,j,n) for j in range(n)]
zs=[site(Z,j,n) for j in range(n)]
H=-sum((s.Integer(j+1)*xs[j] for j in range(n)),s.zeros(2**n))-2*zs[0]*zs[1]-3*zs[1]*zs[2]
for region in ((0,1),(1,),(1,2)):
    cols=[]
    for labels in product(range(4),repeat=len(region)):
        factors=[I]*n
        for j,label in zip(region,labels):
            factors[j]=[I,X,Y,Z][label]
        A=tensor(factors)
        comm=H*A-A*H
        cols.append(s.Matrix(comm).reshape((2**n)**2,1))
    rank=s.Matrix.hstack(*cols).rank()
    dimension=4**len(region)-rank
    assert dimension==1
    local_checks.append({"region_zero_based":list(region),"commutant_dimension":dimension})

result={"scope":"Known Ising strong zero mode; exact energy and architecture applications, no foundational solution","edge_modes":checks,"proper_interval_local_commutants":local_checks,"all_assertions_passed":True}
(HERE/"zero_mode_results.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
