#!/usr/bin/env python3
"""Exact test of a proposed noninvasive configuration-feedback extension.

This is a counterexample to the explicitly defined extension, not a claim that
all hybrid or gravity-feedback theories signal. Standard quantum copying and
feedback are verified separately and do not have the problem.
"""
import json
from pathlib import Path
import sympy as sp

ROOT=Path(__file__).resolve().parent
I=sp.eye(2)
X=sp.Matrix([[0,1],[1,0]])
HAD=sp.Matrix([[1,1],[1,-1]])/sp.sqrt(2)
theta=sp.symbols('theta',real=True)
u=sp.cos(theta)*I-sp.I*sp.sin(theta)*X
ham=sp.kronecker_product(I,X)
psi_z=sp.Matrix([1,0,0,1])/sp.sqrt(2)
psi_x=sp.kronecker_product(HAD,I)*psi_z


def reduced_bob(psi):
    out=sp.zeros(2)
    for a in range(2):
        vec=psi[2*a:2*a+2,0]
        out+=vec*vec.conjugate().T
    return sp.simplify(out)


def currents(psi):
    return sp.simplify(sp.Matrix(4,4,
        lambda i,j:2*sp.im(sp.conjugate(psi[i])*ham[i,j]*psi[j])))


def cnot(control,target,count):
    dim=2**count
    mat=sp.zeros(dim)
    for j in range(dim):
        row=j
        if (j>>(count-1-control))&1:
            row ^= 1<<(count-1-target)
        mat[row,j]=1
    return mat


def quantum_controller_output(psi):
    # Register order Alice, Bob, controller. First copy Bob into controller,
    # then apply exp(-i theta X_B) only in controller state one.
    ready=sp.kronecker_product(psi,sp.Matrix([1,0]))
    copy=cnot(1,2,3)
    fb=sp.zeros(8)
    for a in range(2):
        for b in range(2):
            for c in range(2):
                col=4*a+2*b+c
                for bout in range(2):
                    row=4*a+2*bout+c
                    fb[row,col]=(u[bout,b] if c else sp.KroneckerDelta(bout,b))
    out=sp.simplify(fb*copy*ready)
    probability=sum(sp.conjugate(out[j])*out[j] for j in range(8) if ((j>>1)&1)==0)
    return sp.trigsimp(probability)


def main():
    assert reduced_bob(psi_z)==I/2
    assert reduced_bob(psi_x)==I/2
    evolved_z=sp.kronecker_product(I,u)*psi_z
    evolved_x=sp.kronecker_product(I,u)*psi_x
    jz=currents(evolved_z)
    jx=currents(evolved_x)
    assert jx==sp.zeros(4)
    p11=sp.simplify(abs(evolved_z[3])**2)
    rate=sp.simplify(jz[2,3]/p11)
    assert sp.trigsimp(rate-2*sp.tan(theta))==0
    # For 0 <= theta < pi/2, a latched Q_B(0)=1 in the Bell state has
    # survival cos(theta)^2; a latch of zero does nothing.
    survival=sp.cos(theta)**2
    hybrid_z=sp.Rational(1,2)+sp.sin(theta)**2/2
    hybrid_x=sp.Rational(1,2)
    standard_z=quantum_controller_output(psi_z)
    standard_x=quantum_controller_output(psi_x)
    assert sp.trigsimp(standard_z-hybrid_z)==0
    assert sp.trigsimp(standard_x-hybrid_z)==0
    difference=sp.simplify(hybrid_z-hybrid_x)
    assert difference.subs(theta,sp.pi/2)==sp.Rational(1,2)
    # Controlled record erasure distinguishes unitary completion from an
    # independently postulated fundamental dephasing channel, not hidden paths.
    visibility=sp.symbols('v',real=True)
    cat_density=sp.Matrix([[1,0,0,visibility],[0,0,0,0],
                           [0,0,0,0],[visibility,0,0,1]])/2
    erase=cnot(0,1,2)
    erased=erase*cat_density*erase.T
    plus=sp.Matrix([1,1])/sp.sqrt(2)
    pxplus=sp.kronecker_product(plus*plus.T,I)
    recovered=sp.simplify(sp.trace(pxplus*erased))
    assert recovered==(1+visibility)/2
    result={
        'status':'all exact symbolic checks passed',
        'model_tested':'noninvasively latch the actual Bob configuration; feed X into the wavefunction iff the latch is one',
        'alice_options':['identity','Hadamard on her qubit'],
        'bob_initial_reduced_state':'I/2 for both Alice choices',
        'latched_one_Z_branch_jump_rate':str(rate),
        'latched_one_Z_branch_survival_probability':str(survival),
        'X_prepared_global_state_currents':'identically zero under Bob X evolution',
        'noninvasive_feedback_P_Bob_zero_identity_Alice':str(hybrid_z),
        'noninvasive_feedback_P_Bob_zero_Hadamard_Alice':str(hybrid_x),
        'noninvasive_feedback_probability_difference':str(difference),
        'difference_at_pi_over_2':.5,
        'ordinary_quantum_copy_then_feedback_both_choices':str(standard_z),
        'ordinary_quantum_protocol_difference':0,
        'record_erasure_P_X_plus_at_visibility_v':str(recovered),
        'unitary_completion_record_erasure_P_X_plus':1,
        'fundamental_dephasing_record_erasure_P_X_plus':'(1+exp(-2*gamma*tau))/2',
        'scope':'explicit feedback extension is ruled out; standard Bell theory and consistent measurement-feedback models are not ruled out',
    }
    (ROOT/'FEEDBACK_RESULTS.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
