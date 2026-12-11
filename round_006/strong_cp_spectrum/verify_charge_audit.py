#!/usr/bin/env python3
"""Independent charge-invariant algebra checks; NOT a two-loop amplitude."""
import json
from pathlib import Path
import sympy as s

HERE=Path(__file__).resolve().parent

def main():
    m1,m2,M,MD,f,u,h=s.symbols("m1 m2 M MD f u h",real=True,nonzero=True)
    N=s.Matrix([[m1,0,0,0,0],[0,m2,0,0,0],
                [0,0,MD,-u,s.I*u],[f,0,0,M,0],[0,f,0,0,M]])
    H=N*N.conjugate().T
    U=s.zeros(5);U[0,1]=U[1,0]=h
    QR=s.diag(1,1,1,0,0);QL=s.diag(1,1,2,0,0)
    S=N*QR*N.inv()
    ans=[s.factor(s.im(s.trace(U*H**n*S))) for n in range(3)]
    base=f*f*u*u*h*(m2/m1-m1/m2)
    assert ans[:2]==[0,0] and s.simplify(ans[2]-base)==0
    ward=s.factor(s.im(s.trace(U*H**2*(QL-S))))
    assert s.simplify(ward+base)==0
    samples=[
        (2,3,7,5,s.Rational(4,3),s.Rational(5,2),s.Rational(-2,7),s.Rational(1,3),(1,1,0)),
        (3,5,11,2,s.Rational(3,2),s.Rational(2,3),s.Rational(1,5),s.Rational(5,7),(0,1,0)),
        (5,2,13,3,s.Rational(7,4),s.Rational(4,5),s.Rational(-1,6),s.Rational(13,11),(1,0,0)),
        (2,7,5,3,s.Rational(3,2),s.Rational(1,2),s.Rational(1,3),s.Rational(2,5),(2,3,4))]
    results=[]
    for a,b,c,d,e,j,k,z,(q,qd,t) in samples:
        num=N.subs(dict(zip([m1,m2,M,MD,f,u,h],[a,b,c,d,e,j,k])))
        hd=num*num.conjugate().T
        uu=s.zeros(5);uu[0,1]=uu[1,0]=k
        charge=s.diag(q,q,qd,t,t)
        exact=s.im(s.trace(uu*(z*s.eye(5)+hd).inv()*num*charge*num.inv()))
        ib=e*e*j*j*k*(s.Rational(b,a)-s.Rational(a,b))
        claimed=ib*z*((qd-t)*(z+e*e)+(qd-q)*c*c)/(z*s.eye(5)+hd).det()
        residual=s.factor(exact-claimed)
        assert residual==0
        results.append({"q_d_t":[q,qd,t],"rational_resolvent_residual":str(residual)})
    out={
        "scope":"Exact H^0,H^1,H^2 and Goldstone charge-mismatch identities, plus independent rational checks of parent's resolvent formula; not a gauge-complete amplitude",
        "moments":[str(x) for x in ans],
        "Goldstone_charge_mismatch_moment":str(ward),
        "resolvent_samples":results}
    text=json.dumps(out,indent=2)+"\n"
    (HERE/"charge_audit_results.json").write_text(text)
    print(text,end="")

if __name__=="__main__":main()
