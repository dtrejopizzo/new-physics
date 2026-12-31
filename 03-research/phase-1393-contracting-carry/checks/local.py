from fractions import Fraction as F
from itertools import product
def dot(u,v):
    return sum(x*y for x,y in zip(u,v))
def info(r,w):
    d=1-dot(r,r)
    b=dot(r,w)
    assert d>=0 and (d or not b)
    return dot(w,w)+(b*b/d if d else 0)
total=pure=0
for xyz in product(range(-3,4),repeat=3):
    r=tuple(F(i,3) for i in xyz)
    d=1-dot(r,r)
    if d<0:
        continue
    for w in [(1,0,0),(0,0,1),(1,2,-1),(-r[1],r[0],0)]:
        b=dot(r,w)
        if not d and b:
            continue
        for j in range(1,6):
            s=F(j,6)
            a=s*s
            h=1-r[2]
            rp=(s*r[0],s*r[1],1-a*h)
            wp=(s*w[0],s*w[1],a*w[2])
            slack=a*info(r,w)-info(rp,wp)
            assert slack>=0
            assert slack==(a*(1-a)*(h*b-d*w[2])**2/(d*(d+(1-a)*h*h)) if d else 0)
            total+=1
            pure+=int(not d)
print(total,'SLD identities including',pure,'pure cases')
