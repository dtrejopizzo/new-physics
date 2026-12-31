from fractions import Fraction as F
from itertools import product
# First jets (x=0 value and x derivative) via common denominator R^4.
def mul(a,b):return a[0]*b[0],a[0]*b[1]+a[1]*b[0]
v,w,c=(8,0),(8,16),(-4,-8)
A=tuple(x+y for x,y in zip(mul(v,w),(36,96)))
B=tuple(x+y for x,y in zip(mul(c,c),(36,96)))
L=tuple(sum(row) for row in zip(mul(mul((4,8),(4,8)),v),mul(mul((4,4),(4,4)),w),mul(mul((8,16),(4,4)),c)))
print('A B L',A,B,L)
def minor(g,k,h,b):
    roots={4:[(1,0),(0,1),(-1,0),(0,-1)],3:[(1,0),(0,1),(-1,-1)]}[g]
    R=[(a,r) for a in (0,2) for r in range(1,g)]+[(1,k),(3,h)]
    states={0:(1,0)}
    for a,r in R:
        new={}
        for mask,(u,v) in states.items():
            for j,t in enumerate(b):
                if mask>>j&1 or (a<2 and a!=t):continue
                m=mask|1<<j
                sign=(-1)**(bin(mask>>(j+1)).count("1")+(0 if a<2 else (a-2)*t+j%2))
                x,y=roots[r*(j//2)%g]
                q,s=new.get(m,(0,0))
                new[m]=q+sign*(u*x-v*y),s+sign*(v*x+u*y-(g==3)*v*y)
        states=new
    u,v=states.get((1<<(2*g))-1,(0,0))
    return u*u+v*v-(g==3)*u*v
for g in (3,4):
    for k in range(1,g):
        h=1
        p=d=0
        for b in product(range(2),repeat=2*g):
            z=minor(g,k,h,b)
            p+=z
            d+=z*(2*g-2*sum(b))
        z=(4*g)**(2*g)*2**g
        C,H=[g*(g-1)*A[i]+(g*g*(k==h)-g)*B[i]+g*L[i]+4*g*g*(k+h==g)*(1-i) for i in range(2)]
        pred=F(3,16)**g*F(C,81*g**4)
        score=F(4*(g-4),3)+F(H,C)
        print(g,k,F(p,z)/pred,F(d,p),score)
        assert F(p,z)==pred and F(d,p)==score
assert (A,B,L)==((100,224),(52,160),(128,384))
assert 384*104-224*152==5888 and (384-224)*24==3840
