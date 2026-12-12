#!/usr/bin/env python3
"""Finite certificates for the positive-volume-ensemble obstruction.

This verifies probability/reflection statements in explicitly defined finite
models. It does not declare coordinate half-volumes to be gravitational Dirac
observables, or assume a positive Euclidean measure for quantum gravity.
"""
from pathlib import Path
import hashlib
import json
import sympy as s
import mpmath as mp

HERE=Path(__file__).resolve().parent
checks=[]
mp.mp.dps=60


def zero(name, expr):
    value=s.simplify(expr)
    assert value==0,(name,value)
    checks.append(name)


# General reflection-even splitting V=Vplus+Vminus.
vp,cov=s.symbols('var_half cov_reflection',real=True)
var_total=2*vp+2*cov
zero('general_reflection_variance_identity',var_total/2-vp-cov)
zero('hard_total_volume_negative_reflection_norm',
     (var_total/2-vp).subs(cov,-vp)+vp)

# Any positive two-volume tilt has nonzero response if its support contains
# distinct volumes. The result is a special exact certificate of the general
# covariance identity used in the theorem.
B,V1,V2,w1,w2=s.symbols('B V1 V2 w1 w2',positive=True)
zz=w1*s.exp(-B*V1)+w2*s.exp(-B*V2)
eV=(w1*V1*s.exp(-B*V1)+w2*V2*s.exp(-B*V2))/zz
eV2=(w1*V1**2*s.exp(-B*V1)+w2*V2**2*s.exp(-B*V2))/zz
varV=eV2-eV**2
zero('positive_tilt_volume_response_equals_minus_variance',s.diff(eV,B)+varV)
zero('positive_two_volume_variance_certificate',varV-
     w1*w2*s.exp(-B*(V1+V2))*(V1-V2)**2/zz**2)
zero('log_partition_convexity',s.diff(s.log(zz),B,2)-varV)

# Complete finite two-cell model with scalar fields on each half. The scalar
# action is Ns(qplus^2/vplus+qminus^2/vminus)/2 and the canonical local measure
# is sqrt(Ns/2pi)dq. Its integrals give sqrt(vplus vminus). The classical
# winding action adds Ns(vplus+vminus)/2; c_s=exp(-Ns/2).
t,c1,c2,r1,r2=s.symbols('t c1 c2 r1 r2',positive=True)
sectors=[(r1,c1),(r2,c2)]
states=[]
for rs,cs in sectors:
    for up in [1,2]:
        for um in [1,2]:
            weight=rs*s.sqrt(up*um)*(cs*t)**(up+um)
            states.append((up,um,weight))
Z=sum(z for _,_,z in states)
mean=lambda f:s.factor(sum(f(up,um)*z for up,um,z in states)/Z)
eu=mean(lambda up,um:up)
eu2=mean(lambda up,um:up**2)
euv=mean(lambda up,um:up*um)
ev=mean(lambda up,um:up+um)
ev2=mean(lambda up,um:(up+um)**2)
variance_half=eu2-eu**2
variance_volume=ev2-ev**2
os_norm=euv-eu**2
zero('finite_cells_reflection_symmetry',eu-mean(lambda up,um:um))
zero('finite_cells_volume_response',-t*s.diff(ev,t)+variance_volume)
zero('finite_cells_quantitative_RP_shift_tradeoff',
     variance_volume-2*variance_half-2*os_norm)
H1=c1*t+s.sqrt(2)*(c1*t)**2
H2=c2*t+s.sqrt(2)*(c2*t)**2
posterior1=r1*H1**2/Z
posterior2=r2*H2**2/Z
mu1=(c1*t+2*s.sqrt(2)*(c1*t)**2)/H1
mu2=(c2*t+2*s.sqrt(2)*(c2*t)**2)/H2
zero('finite_cells_positive_mixture_reflection_norm',
     os_norm-posterior1*posterior2*(mu1-mu2)**2)

# Indicators of uplus=1 and uplus=2 span the COMPLETE finite volume algebra.
# Its reflection matrix is the joint probability matrix, a positive sum of
# rank-one matrices before the total-volume condition is imposed.
reflection_matrix=s.Matrix(2,2,lambda i,j:
  sum(w for up,um,w in states if up==i+1 and um==j+1)/Z)
vec1=s.Matrix([c1*t,s.sqrt(2)*c1**2*t**2])
vec2=s.Matrix([c2*t,s.sqrt(2)*c2**2*t**2])
assert (reflection_matrix-(r1*vec1*vec1.T+r2*vec2*vec2.T)/Z).applyfunc(s.simplify)==s.zeros(2)
checks.append('complete_finite_volume_reflection_matrix_is_positive_rank_one_mixture')
zero('complete_reflection_matrix_positive_determinant',reflection_matrix.det()-
     2*r1*r2*t**6*c1**2*c2**2*(c1-c2)**2/Z**2)

# Fixing only the total volume to three leaves the two ordered allocations.
hard=[q for q in states if q[0]+q[1]==3]
ZH=sum(z for _,_,z in hard)
hmean=lambda f:s.factor(sum(f(up,um)*z for up,um,z in hard)/ZH)
zero('hard_volume_partition_shift_identity',ZH/t**3-2*s.sqrt(2)*(r1*c1**3+r2*c2**3))
zero('hard_volume_mean_is_three',hmean(lambda up,um:up+um)-3)
zero('hard_half_volume_variance',hmean(lambda up,um:(up-s.Rational(3,2))**2)-s.Rational(1,4))
hard_norm=hmean(lambda up,um:(up-s.Rational(3,2))*(um-s.Rational(3,2)))
zero('hard_volume_negative_reflection_norm',hard_norm+s.Rational(1,4))
hardGram=s.Matrix([[1,hmean(lambda up,um:up)],
                  [hmean(lambda up,um:um),hmean(lambda up,um:up*um)]])
zero('hard_volume_reflection_Gram_determinant',hardGram.det()+s.Rational(1,4))
hard_reflection=s.Matrix([[0,s.Rational(1,2)],[s.Rational(1,2),0]])
assert sorted(hard_reflection.eigenvals())==[-s.Rational(1,2),s.Rational(1,2)]
checks.append('complete_hard_volume_reflection_matrix_has_negative_eigenvalue')
hard_covariance=s.Matrix([[s.Rational(1,4),-s.Rational(1,4)],
                          [-s.Rational(1,4),s.Rational(1,4)]])
assert sorted(hard_covariance.eigenvals())==[0,s.Rational(1,2)]
checks.append('ordinary_probability_covariance_remains_positive_despite_RP_failure')

# An independent numerical Gaussian integral checks the scalar normalization
# used in the finite cell weights. Positivity of the full mixed field algebra
# follows by conditioning on the positive global sector and factoring halves.
gaussian_checks=[]
for ns in [mp.mpf(1),mp.mpf(2)]:
    for vol in [mp.mpf(1),mp.mpf(2)]:
        val=mp.sqrt(ns/(2*mp.pi))*mp.quad(lambda q:mp.exp(-ns*q*q/(2*vol)),[-mp.inf,0,mp.inf])
        assert abs(val-mp.sqrt(vol))<mp.mpf('1e-50')
        gaussian_checks.append({'N':str(ns),'cell_volume':str(vol),'error':mp.nstr(val-mp.sqrt(vol),8)})
checks.append('independent_scalar_Gaussian_integrals_for_cell_weights')

# Proper positive averaging over a finite cosmological-coefficient interval
# cannot compensate a bulk shift. The volume tilt remains universal.
A,V,delta=s.symbols('A V delta',positive=True)
positive_prior=s.exp(-B*V)*s.sinh(A*V)/(A*V)
zero('proper_uniform_cosmological_prior_retains_volume_tilt',
     positive_prior.subs(B,B+delta)-s.exp(-delta*V)*positive_prior)
ratio=positive_prior.subs(V,V1)/positive_prior.subs(V,V2)
zero('proper_prior_relative_volume_weights_shift',s.diff(s.log(ratio),B)+V1-V2)

# A distinct external-time construction demonstrates the scope limit. If V
# is a prescribed evolution parameter and H_B=H_0+B I, normalized thermal
# states are invariant without fluctuating half-volume observables.
beta,gap=s.symbols('beta gap',positive=True)
thermal=s.diag(s.exp(-beta*B),s.exp(-beta*(B+gap)))
rho=thermal/s.trace(thermal)
target=s.diag(1, s.exp(-beta*gap))/(1+s.exp(-beta*gap))
for i in [0,1]:zero(f'external_time_Hamiltonian_shift_cancels_density_{i}',rho[i,i]-target[i,i])

numeric=[]
for bv in [-2,0,2]:
    sub={t:s.exp(-bv),c1:s.exp(-s.Rational(1,2)),c2:s.exp(-1),r1:s.Rational(1,2),r2:s.Rational(1,2)}
    values={
      'B':bv,
      'mean_total_volume':float(ev.subs(sub).evalf(25)),
      'variance_total_volume':float(variance_volume.subs(sub).evalf(25)),
      'variance_half_volume':float(variance_half.subs(sub).evalf(25)),
      'reflection_norm_centered_half_volume':float(os_norm.subs(sub).evalf(25))}
    assert values['variance_total_volume']>0
    assert values['reflection_norm_centered_half_volume']>=0
    assert values['variance_total_volume']>=2*values['variance_half_volume']-1e-14
    numeric.append(values)
assert numeric[0]['mean_total_volume']>numeric[1]['mean_total_volume']>numeric[2]['mean_total_volume']
checks.append('finite_positive_ensemble_response_and_RP_tradeoff_at_three_bulk_terms')

result={
 'round':'007','status':'exact conditional obstruction for positive Euclidean volume ensembles; not a universal gravity no-go',
 'checks_passed':len(checks),'checks':checks,
 'theorem':{
  'response':'d<BulkVolume>/dB=-Var(BulkVolume)',
  'RP_identity':'<Theta F F>=Var(V)/2-Var(Vplus), F=Vplus-<V>/2',
  'consequence':'Exact shift independence forces fixed V; RP then forces deterministic measurable half-volume.',
  'hypotheses':['B-independent positive measure and domain','finite differentiable exponential moments',
    'reflection-invariant normalized measure','V=Vplus+Theta Vplus',
    'Vplus belongs to the physical positive-time algebra']},
 'finite_cell_certificate':{'allowed_cell_volumes':[1,2],
   'canonical_scalar_sectors':[1,2],'hard_total_volume':3,
   'hard_reflection_norm':'-1/4','hard_Gram':str(hardGram),
   'complete_hard_reflection_matrix':str(hard_reflection),
   'hard_ordinary_covariance_matrix':str(hard_covariance),
   'unconstrained_complete_reflection_matrix':'(rho1*v1*v1^T+rho2*v2*v2^T)/Z, v_s=(c_s*t,sqrt(2)*c_s^2*t^2)',
   'positive_unconstrained_results':numeric,'independent_Gaussian_checks':gaussian_checks},
 'scope_limits':[
  'Coordinate half-volumes need not be gravitational Dirac observables.',
  'A gauge-fixed or complex gravitational contour need not define the positive measure assumed here.',
  'At fixed background all coordinate volumes are deterministic; the theorem causes no new problem.',
  'With a pointwise prescribed volume form, coordinate half-volumes are deterministic; relational regions require a separate algebra audit.',
  'External volume used as an evolution parameter is different from a fluctuating volume observable.',
  'No blanket exclusion of unimodular gravity, vacuum energy sequestering or a UV completion is claimed.'],
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
}
(HERE/'volume_obstruction_results.json').write_text(json.dumps(result,indent=2)+'\n')
print(f'PASS {len(checks)} exact and numerical checks')
print('Hard two-cell total volume gives reflection norm -1/4.')
print('Unconstrained positive mixtures retain d<V>/dB=-Var(V), as required.')
print('Physical-algebra, contour and external-time qualifications are part of the theorem.')
