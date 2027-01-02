from fractions import Fraction as F
from itertools import product
def pf(v):
    a,b,c,d,e,f=v
    return a*f-b*e+c*d
n=0
for signs in product((-1,1),repeat=12):
    m=[F(s*(i+1),64) for i,s in enumerate(signs[:6])]
    d=[F(s*(7-i),64) for i,s in enumerate(signs[6:])]
    p=m[0]*d[5]+m[5]*d[0]-m[1]*d[4]+m[2]*d[3]-d[1]*m[4]+d[2]*m[3]
    def words(k):
        v=[a+k*b for a,b in zip(m,d)]
        return [(1+s*v[0]+t*v[5]+s*t*pf(v))/4 for s,t in product((-1,1),repeat=2)]
    diff=[a-b for a,b in zip(words(1),words(-1))]
    best=max(sum(x for i,x in enumerate(diff) if mask>>i&1) for mask in range(16))
    assert best==max(abs(d[0]),abs(d[5]),abs(p),(abs(d[0])+abs(d[5])+abs(p))/2)
    n+=1
print(n,'rational frame tests, 16 events each: OK')
