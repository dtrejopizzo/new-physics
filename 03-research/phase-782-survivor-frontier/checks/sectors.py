from fractions import Fraction as F
from itertools import product
def rotate(v,i,j,c,s):
    out={}
    for w,a in v.items():
        out[w]=out.get(w,0)+a*(c if w[i]!=w[j] else 1)
        if w[i]!=w[j]:
            y=list(w)
            y[i],y[j]=w[j],w[i]
            y=tuple(y)
            out[y]=out.get(y,0)+a*s*(2*w[i]-1)
    return out
pairs=[(F(1),F(0)),(F(12,13),F(5,13)),(F(4,5),F(3,5))]
for (c,s),(d,t),sign in product(pairs,pairs,(-1,1)):
    v={(0,0,0,0):F(1,2),(1,1,1,1):F(sign,2),
       (0,0,1,1):F(1,2),(1,1,0,0):F(sign,2)}
    v=rotate(rotate(v,0,2,c,s),1,3,d,t)
    assert sum(a*a for a in v.values())==1
    odd=sum(a*a for w,a in v.items() if w[0]!=w[1])
    assert odd==((s*d)**2+(c*t)**2-2*sign*c*s*d*t)/2
print('18 stopped rotation and parity identities OK')
for j in range(1,25):
    for k in range(25):
        e,r=F(1,2**j),F(1,2**k)
        w=[e**4,e**2*r**2,e*r**6]
        i=0 if e>=r else 1 if e>=r**4 else 2
        assert w[i]==max(w) and e**3*r**2<=w[i]
print('600 rational crossover checks OK')
