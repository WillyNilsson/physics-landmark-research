#!/usr/bin/env python3
"""An exact obstruction to extending special mass-phase traces to all kernels.

Polynomial degree counts factors of H=M M^T, not Feynman loops. No word in
this program is asserted to be a complete diagram or its evaluated coefficient.
"""
from pathlib import Path
import json
import sympy as sp

HERE = Path(__file__).resolve().parent
x,y,c,h,r,t,w,A,B = sp.symbols("x y c h r t w A B", real=True)
H = sp.Matrix([[x,0,0,r,0],[0,y,0,0,t],[0,0,c,w,w],
               [r,0,w,h,0],[0,t,w,0,h]])
Q = sp.diag(0,0,A,B,B)
E = sp.zeros(5)
E[0,1],E[1,0] = 1,-1
powers = [sp.eye(5)]
for _ in range(5):
    powers.append((powers[-1]*H).applyfunc(sp.expand))

checked = 0
nonzero = []
for degree in range(6):
    for p in range(degree+1):
        for q in range(degree-p+1):
            s = degree-p-q
            val = sp.factor(sp.trace(E*powers[p]*Q*powers[q]*Q*powers[s]))
            checked += 1
            if degree < 5:
                assert val == 0
            elif val != 0:
                nonzero.append({"p":p,"q":q,"r":s,"trace":str(val)})

target = sp.factor(sp.trace(E*H*Q*powers[2]*Q*powers[2]))
assert sp.expand(target-B**2*r*t*w**2*(x-y)) == 0
m1,m2,d,u,f,F = sp.symbols("m1 m2 d u f F", positive=True, real=True)
M = sp.Matrix([[m1,0,0,0,0],[0,m2,0,0,0],[0,0,d,-u,-u],
               [f,0,0,F,0],[0,f,0,0,F]])
physical = {x:m1**2,y:m2**2,c:d**2+2*u**2,h:f**2+F**2,
            r:m1*f,t:m2*f,w:-u*F}
assert H.subs(physical) == M*M.T
formula = sp.factor(target.subs(physical))
assert sp.expand(formula-B**2*m1*m2*f**2*u**2*F**2*(m1**2-m2**2)) == 0

# An integer, positive-mass texture is an exact counterexample to the proposed
# universal trace zero. Positive definiteness follows from det(M) != 0.
example = {m1:2,m2:3,d:5,u:7,f:11,F:13,A:17,B:19}
Mn = M.subs(example)
Hn = Mn*Mn.T
Qn = Q.subs(example)
literal = sp.trace(E*Hn*Qn*Hn**2*Qn*Hn**2)
predicted = formula.subs(example)
assert Mn.det() != 0 and literal == predicted and literal != 0

# Reversing the word must reverse its antisymmetric trace.
reversed_word = sp.trace(E*powers[2]*Q*powers[2]*Q*H)
assert sp.expand(target+reversed_word) == 0

out = {
    "status":"passed",
    "polynomial_words_checked":checked,
    "all_words_through_H_degree_four_zero":True,
    "nonzero_H_degree_five_words":nonzero,
    "physical_trace_formula":str(formula),
    "exact_integer_counterexample":{
        "parameters":{str(k):int(v) for k,v in example.items()},
        "det_M":str(Mn.det()),"literal_trace":str(literal),
        "factorized_trace":str(predicted)
    },
    "scope":"Obstruction to an arbitrary-interleaved-kernel trace zero for the aligned texture; the special inverse-mass/resolvent traces remain zero.",
    "not_claimed":[
        "A complete direct-theta graph has this kernel",
        "The complete next-order angle is nonzero",
        "H polynomial degree is a Feynman-loop count",
        "A bound on nonanalytic full matching functions"
    ]
}
HERE.joinpath("higher_order_obstruction_results.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))
