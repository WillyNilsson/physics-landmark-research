#!/usr/bin/env python3
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import factorial
import json
from pathlib import Path
counts=Counter(sum(j*j for j in h) for h in product(range(-2,3),repeat=3)
               if 0 < sum(j*j for j in h) <= 8)
assert counts=={1:6,2:12,3:8,4:6,5:24,6:24,8:12}
r={1:F(1),2:F(708,1000),3:F(578,1000),4:F(1,2),5:F(448,1000),6:F(409,1000),8:F(354,1000)}
assert all(k*a*a>=1 for k,a in r.items())
S=sum(counts[k]*r[k] for k in r);assert S<47
assert sum(F(7,3)**j/factorial(j) for j in range(8))>10
radius=F(27,10**7)*(F(1,12)+F(3,2)+47*66)+F(3,2)/(48*10**7)
assert radius<F(1,96)
for n in range(251):
    t=F(1,4)
    total=sum((j+3)*t**j for j in range(n))
    assert (1-t)**2*total == 3-2*t-t**n*((n+3)-(n+2)*t)
    assert total<=F(40,9)
D=(12-F(5,4))**2-F(3,2); effective=F(3,4)+F(9,16)/D
assert F(5,4)**2>F(3,2) and D==F(1825,16)
assert effective<F(151,200) and F(151,200)**5<F(1,4)
assert 4*F(151,200)**5<F(991,1000)**2
assert 6*F(1,24)**2==F(1,96)
result={'reciprocal_squared_length_counts':dict(sorted(counts.items())),
        'shell_weight_upper':str(S),'uniform_radius':'1/10000000',
        'scaled_remainder_margin_upper':str(radius),'scaled_quadratic_margin':'1/96',
        'envelope_D_lower':str(D),'envelope_effective_depth_upper':str(effective),
        'ratio_upper_squared':str(4*F(151,200)**5),'fixed_low_frequency_variance':'1/96'}
print(json.dumps(result,indent=2))
Path(__file__).with_name('certificates.json').write_text(json.dumps(result,indent=2)+'\n')
