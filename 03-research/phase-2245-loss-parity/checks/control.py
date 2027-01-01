from fractions import Fraction as F
from math import factorial
a,b=F(5,24),F(7,96)
for d in range(7):
    q=F(2**d,64)
    assert (a*q+b)**2>=q/16
assert b>F(1,32)
assert F(85,100)**6>F(3,8)
coslo=1-(F(22,7)/16)**2/2
margin=F(1,8)-b
assert (F(7,10)*coslo-a)*F(3,8)-F(1,8)>margin>F(1,20)
w=40000
exp=w*F(1,20)**2/8
tail=16/sum(exp**j/factorial(j) for j in range(81))
assert tail<F(6,100000)
print('witness false alarm upper ppb',int(tail*10**9)+1)
print('witness miss upper ppb',int(tail*10**9/16)+1)
n=60000
q=F(3,8)
v=F(4,5)
assert n+w==100000
risk,B=min((4*F(1,j*j)+16*j/(n*q*v*v),j) for j in range(1,101))
print('bins',B,'squared chord risk upper ppm',int(risk*10**6)+1)
assert risk<F(33,1000)
from itertools import product
from collections import Counter
from math import prod
# Verify all settings at v=1. An independent final sign gives any smaller v.
bits=list(product(range(2),repeat=4))
signs=list(product((-1,1),repeat=4))
for g in bits:
    for x,y in product(range(2), repeat=2):
        j=next(j for j in range(2) if (sum(g)+j+y)%2==0)
        phase=(-1)**((sum(g)+j+y)//2)
        for mask in bits:
            hist=Counter()
            for t in signs:
                for h in product((-1,1),repeat=2):
                    out=tuple(a for a,b in zip(t,mask) if b)+(h[x],phase*h[j]*prod(t))
                    hist[out]+=1
            if sum(mask)<4 or x!=j:
                assert len(hist)==2**(sum(mask)+2) and len(set(hist.values()))==1
            else:
                assert len(hist)==32 and all(prod(o)==phase and count==2 for o,count in hist.items())
print('local simulation: 64 settings x 16 masks verified')
