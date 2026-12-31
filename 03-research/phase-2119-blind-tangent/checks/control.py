from fractions import Fraction as F
from itertools import product
from math import prod,isqrt
def experiment(e,alt,d):
    tab={}
    for j in (1,2):
        for s,L in ((0,F(1,100)),(j,F(99,100))):
            for a,b in product(range(2),repeat=2):
                W=L*F(1 if a==b else 19,40)
                p=[e*(s==1)/2,e*(a+(s==2 and alt==b))/2,e*b/2]
                for bits in product(range(2),repeat=3):
                    row=tab.setdefault(bits[:d],[0,0])
                    row[j-1]+=W*prod(t if bit else 1-t for t,bit in zip(p,bits))
    assert all(sum(v[i] for v in tab.values())==1 for i in (0,1))
    return {k:((a+b)/2,(a-b)/2) for k,(a,b) in tab.items()}
L=F(99,100);g=F(1,2);b=F(9,80);v=g*b
def psd(x,y,z):
    return x>=0 and z>=0 and x*z>=y*y
def solve(e,alt):
    t=experiment(e,alt,3)
    if alt==2: alt=0
    a,u=t[0,1,0];c,w=t[0,0,1]
    f=e*v*(1-L/2-e*L/4);h=e*v*(L/2-e*L/4)
    assert a*c>f*f
    off=(2*h-f*(u/a+w/c))/(a+c-f*f*(1/a+1/c))
    i=(u-f*off)/a;j=(w-f*off)/c
    direct=sum(y*y/x for x,y in t.values())
    J=direct+u*i+2*h*off+w*j-u*u/a-w*w/c
    slope=2*h*off
    return J,direct,slope
def longitudinal(e,ratio,alt):
    global v
    prev=v
    v=ratio*prev
    try:return solve(e,alt)[0]
    finally:v=prev
def down(x):
    return isqrt(int(x*10**12))
x=[F(1,2),F(3,4),F(1)]
weights=[]
for i,z in enumerate(x):
    a,c=[u for j,u in enumerate(x) if j!=i]
    weights.append(-z*(a+c)/((z-a)*(z-c)))
assert sum(weights)==1 and sum(a*b for a,b in zip(weights,x))==sum(a/b for a,b in zip(weights,x))==0
W=sum(map(abs,weights))
print('weights',*weights,W)
N=100000
r2=F(316228,10**8)
assert N*r2**2>1
for e in [F(2,5),F(9,10),F(1)]:
    J,di,slope=solve(e,1)
    assert J==max(solve(e,z)[0] for z in range(3))
    assert slope>0
    k=r2/(r2*J+F(9,N))
    bias=max(abs(k*D0-1) for D0 in (J,J+3*slope))
    upper=9*k*k*J/N+r2*bias*bias
    J2=max(longitudinal(e,2,z) for z in range(3))
    loss=F(9,N)/J
    print(e,'J,9/J millionths',int(J*10**6),int(9/J*10**6),'center lower, shrink upper, direct upper',down(loss),down(upper)+1,down(F(9,N)/di)+1)
    if e!=F(2,5):
        target=F(14410 if e==F(9,10) else 13640,10**6)
        eps=(10**6-down(target**2*N*J2/9)-1)//W
        assert (1-W*F(eps,10**6))**2*9>N*J2*target**2
        print('response defect exceeds millionths',eps)
