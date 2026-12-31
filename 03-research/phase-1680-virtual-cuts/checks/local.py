from itertools import product
from fractions import Fraction as F
axes=[(0,0,0,1),(0,0,1,0),(0,1,0,1)]
weights=[sum(sum(v[i]*u[i^1] for i in range(4))%2 for u in axes)
         for v in product(range(2),repeat=4) if any(v)]
assert weights.count(0)==1 and min(w for w in weights if w)==1
for d in map(F,['0','1/100','1/2','1']):
    vals=sorted(((1-d)**w for w in weights),reverse=True)
    assert vals[:2]==[1,1-d]
    print(d,vals[1]**2)
# Rotating output axis ((1-t²),2t)/(1+t²) at t=0
for t in [F(1,10),F(1,1000)]:
    z,x=(1-t*t)/(1+t*t),2*t/(1+t*t)
    assert z*z+x*x==1 and x/t>1 and z==1-t*x
    print(t,x/t)
