from itertools import product
from fractions import Fraction as F
count=0
for vals in product(range(-1,2),repeat=7):
    f=dict(zip(range(-3,4),vals))
    full=sum(f[j]*f[-j] for j in f)
    for k in range(4):
        z=sum(f[j]*f[-j] for j in range(-k,1))
        tail=2*sum(f[j]*f[-j] for j in range(k+1,4))
        assert full==2*z-f[0]**2+tail
        count+=1
print("paired tails",count)
for i,j in product(range(-16,17),repeat=2):
    e,z=F(i,64),F(j,64)
    assert (1+e)*(1-z)-1+z==e-e*z
print("feedback identities",33**2)
