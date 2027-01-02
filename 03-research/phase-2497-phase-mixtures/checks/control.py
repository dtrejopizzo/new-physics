from fractions import Fraction as F
from itertools import product
def evolve(x,mask,tag):
    a=1
    for j in (0,1,3,2):
        if j==3:
            if tag:
                if x&5==5:
                    a=-a
                x=((x&1)<<2)|(x&2)|((x&4)>>2)
        elif x&mask&(1<<j):
            a=-a
    return x,a
signs=list(product((-1,1),repeat=8))
gram=[[sum(s[i]*s[j] for s in signs) for j in range(8)] for i in range(8)]
hist=list(product(range(8),range(2)))
for u,v in product(hist,repeat=2):
    ref=sim=0
    for x in range(8):
        i,a=evolve(x,*u)
        j,b=evolve(x,*v)
        ref+=a*b*(i==j)
        sim+=a*b*gram[i][j]
    assert sim==256*ref
# sqrt(2)<1.42, 2.7<e<3 from the exponential series
assert F(142,100)**2>2
assert (3-2*F(142,100))/16==F(1,100)
assert F(6,16*2500)==F(3,20000)
assert 8-30*(1-F(10,27)) < -7
assert -8+3000*2*F(3,20000) < -7
assert F(27,10)**7>1000
print('256 history pairs and both trial bounds OK')
