#!/usr/bin/env python3
"""Finite positive-Higgs-mass kernel, analytic moment and regions checks.

This verifies the specified three-graph Green-function remainder, not a
physical theta angle or a complete gauge-invariant operator matching.
"""
from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.special import roots_legendre

HERE=Path(__file__).resolve().parent
mp.mp.dps=60
LP=16*mp.pi**2


def kernel_f(z):
    z=mp.mpf(z)
    if not z>0:
        raise ValueError('z must be positive')
    L=mp.log(z)
    if z>mp.mpf('1e10'):
        # The omitted term is O(log(z)/z^5). With the threshold above it
        # cannot affect any precision quoted by this verifier.
        return ((mp.mpf(3)/4-mp.mpf(3)*L/2)/z**2
                +(mp.mpf(9)*L/2-mp.mpf(17)/4)/z**3
                +(mp.mpf(115)/8-mp.mpf(27)*L/2)/z**4)
    return (1/(2*(z+1))-z*z*L/(2*(z+1))
            +(z+mp.mpf('0.5')-1/(2*z))*mp.log1p(z)
            -mp.sqrt(z*(z+4))*mp.asinh(mp.sqrt(z)/2))


def kernel_parameter(z):
    """Independent Schwinger/parameter representation, a,b integrated out."""
    z=mp.mpf(z)
    def integrand(t):
        if t==0 or t==1:
            return mp.mpf(0)
        c=z*t*(1-t)
        L=mp.log1p(t/c)+mp.log1p((1-t)/c)-mp.log1p(1/c)
        F=(c*mp.log(c)-(c+t)*mp.log(c+t)
           -(c+1-t)*mp.log(c+1-t)+(c+1)*mp.log(c+1))
        return c*L-F
    return 3*z/(2*(z+1))*mp.quad(integrand,[0,mp.mpf('0.5'),1])


def normalized_kernel(a,b):
    """Q=ab*integral f/[(z+a)(z+b)], so R=h Q/(LP^2 A B)."""
    a,b=mp.mpf(a),mp.mpf(b)
    if not a>0 or not b>0:
        raise ValueError('mass-squared ratios must be positive')
    knots=sorted(set([mp.mpf(x) for x in [-45,-10,0,10,20,35,50]]
                     +[mp.log(x) for x in [a,b] if -45<mp.log(x)<50]))
    def at_log(t):
        z=mp.exp(t)
        return z*kernel_f(z)/(1+z/a)/(1+z/b)
    value=mp.quad(at_log,knots)
    assert -1<value<0
    return value


def independent_Q11(n):
    """Two-dimensional Gaussian quadrature of the parameter representation.

    z=x/(1-x) and a=b=1 cancel the two denominator factors against the
    Jacobian. This does not evaluate the closed form kernel_f.
    """
    x,w=roots_legendre(n);x=(x+1)/2;w=w/2
    z=x[:,None]/(1-x[:,None]);t=x[None,:]
    c=z*t*(1-t)
    L=np.log1p(t/c)+np.log1p((1-t)/c)-np.log1p(1/c)
    F=(c*np.log(c)-(c+t)*np.log(c+t)
       -(c+1-t)*np.log(c+1-t)+(c+1)*np.log(c+1))
    vals=(3*z/(2*(z+1))*(c*L-F))@w
    return float(w@vals)


def algebra_checks():
    z=sp.symbols('z',positive=True)
    t=sp.asinh(sp.sqrt(z)/2)
    f=(1/(2*(z+1))-z*z*sp.log(z)/(2*(z+1))
       +(z+sp.Rational(1,2)-1/(2*z))*sp.log(1+z)-sp.sqrt(z*(z+4))*t)
    G=((z*z+z+1)*sp.log(1+z)/2-(z*z/4-z/2)*sp.log(z)
       -sp.log(z)*sp.log(1+z)/2-(z+2)*sp.sqrt(z*(z+4))*t/2+2*t*t)
    assert sp.simplify(sp.diff(G,z)-f)==0
    assert sp.limit(G,z,0,dir='+')==0
    # Expand the exact primitive at infinity with L=log(z) independent
    # while performing the algebra. This controls polynomial cancellations.
    x,L=sp.symbols('x L',positive=True)
    tx=L/2+sp.log((1+sp.sqrt(1+4*x))/2)
    Gx=((x**-2+x**-1+1)*(L+sp.log(1+x))/2
        -(x**-2/4-x**-1/2)*L-L*(L+sp.log(1+x))/2
        -(x**-1+2)*x**-1*sp.sqrt(1+4*x)*tx/2+2*tx*tx)
    asym=sp.series(Gx,x,0,3).removeO().expand()
    assert asym.coeff(x,0)==-1
    assert sp.simplify(asym.coeff(x,1)-(3*L/2+sp.Rational(3,4)))==0

    # Bubble reduction, with a common UV constant shown to cancel.
    B00,B0h,Bhh,T,U,h=sp.symbols('B00 B0h Bhh T U h')
    P=z*h
    JA=(B0h+T-P/h*(B00-B0h))/2
    JC=(B0h-Bhh)/h
    JB=(Bhh-T+(P+h)*JC)/2
    Rp=sp.factor(-JA/(P+h)+JB/P-JC+T/(P+h))
    numerator=z*z*B00+(1-z-2*z*z)*B0h+z*(z+1)*Bhh-T
    assert sp.cancel(Rp-numerator/(2*h*z*(z+1)))==0
    shifted=numerator.subs({B00:B00+U,B0h:B0h+U,Bhh:Bhh+U,T:T+U})
    assert sp.expand(shifted-numerator)==0

    # Exact remainder identity from the three massive graphs and product.
    K,P,C,h=sp.symbols('K P C h',positive=True);Q=K+P-2*C
    expr=(-(K-C)/((P+h)*Q)+C/(P*(Q+h))-1/(Q+h)+1/(P+h))/(K*(K+h))
    rem=h*(C*(P+Q)-P*K)/(P*(P+h)*K*(K+h)*Q*(Q+h))
    assert sp.cancel(expr-rem)==0

    # All-soft cancellation after the variable transformation exchanging
    # Y=y^2 and Z=(x+y)^2 in the second term.
    X,Y,Z,h=sp.symbols('X Y Z h',positive=True)
    soft_A=(Z-X-Y)/(2*X*(X+h)*Y*(Z+h))
    soft_B=-(Z+Y-X)/(2*X*(X+h)*Y*(Z+h))
    assert sp.cancel(soft_A+soft_B+1/(X*(X+h)*(Z+h)))==0

    # Hard-region inner integral is evanescent; retain it through the outer
    # integral. The gamma recurrence is exact, not a numerical fit.
    e=sp.symbols('e')
    g11=sp.gamma(e)*sp.gamma(1-e)**2/sp.gamma(2-2*e)
    g22=sp.gamma(2+e)*sp.gamma(-e)**2/sp.gamma(-2*e)
    ratio=sp.simplify(sp.expand_func(g22/g11))
    assert sp.simplify(ratio+2*(1+e)*(1-2*e))==0
    assert sp.simplify(ratio/2+(1-e)-2*e*e)==0
    return dict(primitive_derivative='0',primitive_at_zero='0',
                primitive_at_infinity='-1',integral_of_f='-1 exactly',
                soft_region_combination='0 in d dimensions',
                hard_inner_coefficient='2 epsilon^2 B11 h/P^2',
                kernel_bound='-h/[(16pi^2)^2 A B] < R < 0 for h,A,B>0',
                no_total_angle_claim=True)


def hard_region_limit(a,b,e):
    a,b,e=mp.mpf(a),mp.mpf(b),mp.mpf(e)
    g11=mp.gamma(e)*mp.gamma(1-e)**2/mp.gamma(2-2*e)
    quotient=((a**(-1-2*e)-b**(-1-2*e))/(b-a)
              if a!=b else (1+2*e)*a**(-2-2*e))
    J=mp.pi/mp.sin(-2*mp.pi*e)*quotient/mp.gamma(2-e)
    return 2*e*e*g11*J*a*b


def numerical_checks():
    parameter=[]
    for z in ['.01','.1','1','10','100']:
        z=mp.mpf(z);closed=kernel_f(z);other=kernel_parameter(z)
        error=abs(closed-other)
        assert error<mp.mpf('1e-48')
        parameter.append(dict(z=str(z),kernel=mp.nstr(closed,25),
                              independent_parameter_error=mp.nstr(error,8)))
    q11=normalized_kernel(1,1)
    independent=[dict(nodes=n,value=independent_Q11(n)) for n in [128,256,512]]
    errors=[abs(mp.mpf(v['value'])-q11) for v in independent]
    assert errors[2]<mp.mpf('7e-12') and errors[2]<errors[1]<errors[0]
    samples=[]
    for a,b in [(1,1),(10,10),(100,100),(1000,1000),(10**6,10**6)]:
        q=normalized_kernel(a,b)
        samples.append(dict(a=a,b=b,normalized_kernel=mp.nstr(q,25)))
    regions=[]
    for e in ['.001','.00001','.0000001']:
        val=hard_region_limit(2,7,e)
        regions.append(dict(epsilon=e,AB_times_hard_coefficient=mp.nstr(val,25)))
    assert abs(hard_region_limit(2,7,'1e-10')+1)<mp.mpf('1e-8')
    return dict(parameter_kernel_cross_checks=parameter,
                independent_full_parameter_quadrature_Q11=independent,
                Q11_reference=mp.nstr(q11,35),
                independent_Q11_final_error=float(errors[-1]),
                finite_mass_samples=samples,hard_region_epsilon_limit=regions)


def benchmark():
    # h is a positive Euclidean probe, not the unbroken-SM potential m^2.
    M=mp.mpf(3000);ms=mp.mpf('9412618.297666874');h=mp.mpf(125)**2
    A,B=M*M,ms*ms;a,b=A/h,B/h
    q=normalized_kernel(a,b)
    R=h*q/(LP**2*A*B)
    # Holding the old effective mixing and scalar quartic fixed would make
    # m_s proportional to 1/epsilon. This is only a scale illustration;
    # the new UV embedding must supply its own matched scalar spectrum.
    illustrative=[]
    for eps in ['0.0001','0.001','0.1']:
        mass=ms*mp.mpf('.0001')/mp.mpf(eps)
        qb=normalized_kernel(A/h,mass*mass/h)
        illustrative.append(dict(epsilon=eps,scalar_mass_GeV=mp.nstr(mass,16),
            normalized_kernel=mp.nstr(qb,22),
            status='Fixed-low-energy-mixing scaling only; not a UV-spectrum fit.'))
    return dict(M_GeV=str(M),m_s_GeV=str(ms),positive_probe_h_GeV2=str(h),
                normalized_kernel=mp.nstr(q,30),
                R_GeV_minus2=mp.nstr(R,30),
                rigorous_absolute_kernel_bound_GeV_minus2=mp.nstr(h/(LP**2*A*B),30),
                scalar_scale_illustrations=illustrative,
                angle='Not computed: coupling completion and physical matching are missing.')


def main():
    result=dict(scope='Finite positive-common-Higgs-mass three-graph remainder only',
                algebra=algebra_checks(),numerics=numerical_checks(),benchmark=benchmark(),
                missing=['quartic/vev/EOM operator completion',
                         'gauge/Goldstone and full fermion-mass matching',
                         'direct topological and dipole matching',
                         'new UV-messenger/scalar/gauge thresholds'])
    text=json.dumps(result,indent=2)+'\n'
    (HERE/'kernel_results.json').write_text(text)
    print(text,end='')


if __name__=='__main__':
    main()
