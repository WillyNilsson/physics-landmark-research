#!/usr/bin/env python3
"""Exact flavor-matrix construction and leakage diagnostic.
Not a UV-complete model; not a QCD simulation or Physics Commons checker.
"""
from pathlib import Path
import itertools,json
import sympy as s
ROOT=Path(__file__).resolve().parent
I=s.I
A=s.Matrix([[3,I,1],[-I,4,1],[1,1,5]])
Du=s.diag(1,2,5)
Dd=s.diag(1,3,7)
Mu=Du
Md=Dd*A
Hu=Mu*Mu.conjugate().T
Hd=Md*Md.conjugate().T
comm=Hu*Hd-Hd*Hu
assert A==A.conjugate().T
assert all(A[:i,:i].det()>0 for i in [1,2,3])
assert s.im(Md.det())==0 and Md.det()>0
assert s.im(comm.det())!=0

def evaluate_word(word):
    z=s.eye(3)
    for letter in word:z=z*({'u':Hu,'d':Hd}[letter])
    return s.expand(s.trace(z))

# For Hermitian generators, conjugating a trace reverses the word.
# If reversal is a cyclic rotation, the trace is necessarily real.
# This enumeration is dimension-independent and establishes the finite
# combinatorial premise for every binary word of lengths 1 through 5.
def cyclic_rotations(word):
    return [word[i:]+word[:i] for i in range(len(word))]

word_classes=[]
for alphabet_size in [2,3]:
    for n in range(1,7):
        bad=[w for w in itertools.product(range(alphabet_size),repeat=n)
             if w[::-1] not in cyclic_rotations(w)]
        if alphabet_size==2 and n<6: assert not bad
        word_classes.append(dict(alphabet_size=alphabet_size,length=n,
                                 exceptions=[list(w) for w in bad]))
        if bad: break
extra_cubic=s.im(s.trace(A*Hu*Hd))
assert extra_cubic==282
# A acts in the right-handed down-quark space, whereas Hu and Hd act in
# the common left-handed space. The 282 expression is only algebraic.
# A correctly transforming source in the common left space is Dd*A*Dd^dagger.
T=Dd*A*Dd.conjugate().T
common_left_cubic=s.im(s.trace(T*Hu*Hd))
assert common_left_cubic==8112
U=s.diag(I,1,1)
Hu_rephased=U*Hu*U.conjugate().T
Hd_rephased=U*Hd*U.conjugate().T
T_rephased=U*T*U.conjugate().T
mixed_space_rephased=s.im(s.trace(A*Hu_rephased*Hd_rephased))
assert mixed_space_rephased==-966
assert s.im(s.trace(T_rephased*Hu_rephased*Hd_rephased))==common_left_cubic
words=[]
for n in range(1,7):
    nonreal=[]
    for word in itertools.product('ud',repeat=n):
        im=s.im(evaluate_word(word))
        if im!=0:nonreal.append((''.join(word),str(im)))
    words.append(dict(length=n,words_tested=2**n,nonreal_traces=nonreal))
    if n<6:assert not nonreal
assert words[-1]['nonreal_traces']
# A generic finite matching correction can reintroduce a determinant phase.
e=s.symbols('epsilon',real=True)
E11=s.diag(1,0,0)
newdet=s.expand((Md+I*e*E11).det())
leak=s.simplify(s.im(s.trace(Md.inv()*I*E11)))
# For a special linear flow dM/dt=G_L M + M G_R,
# d log det(M)/dt=Tr(G_L)+Tr(G_R), real for Hermitian generators.
# This identity is derived in the accompanying note, not assumed for thresholds.
out=dict(description='Illustrative exact matrices; no quark-mass or CKM fit',A=str(A),Mu=str(Mu),Md=str(Md),
    A_leading_principal_minors=[str(A[:i,:i].det()) for i in [1,2,3]],
    det_Mu=str(Mu.det()),det_Md=str(Md.det()),
    Im_det_commutator=str(s.im(comm.det())),
    threshold_det=str(newdet),threshold_phase_derivative=str(leak),
    trace_word_enumeration=words,
    universal_word_reversal_enumeration=word_classes,
    algebraic_mixed_space_cubic_trace_not_a_physical_invariant=str(extra_cubic),
    mixed_space_trace_after_left_rephasing=str(mixed_space_rephased),
    common_left_spurion_T=str(T),
    common_left_spurion_cubic_invariant=str(common_left_cubic),
    common_left_spurion_cubic_invariant_after_rephasing=str(s.im(s.trace(T_rephased*Hu_rephased*Hd_rephased))),
    interpretation='Real quark determinants and nonzero weak-CP invariant coexist, but generic threshold correction leaks into theta. Numerical trace evaluation is an exact example. The separate cyclic-reversal enumeration proves trace reality for all binary Hermitian words of length at most five.')
(ROOT/'flavor_transport_results.json').write_text(json.dumps(out,indent=2)+'\n')
for k in ['A_leading_principal_minors','det_Mu','det_Md','Im_det_commutator','threshold_det','threshold_phase_derivative']:print(k,out[k])
for row in words:print('words',row['length'],'count',row['words_tested'],'nonreal',len(row['nonreal_traces']))
