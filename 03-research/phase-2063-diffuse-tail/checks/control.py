from fractions import Fraction as F
from math import comb,isqrt
def q(s):return F(str(s))
def root(x):
    return F(1+isqrt(int(x*10**24)),10**12)
b=q(.054); j=1-b; C=b*j
assert root(q(.243))+q(.026)*root(q(.387))<F(5099,10000)
assert F(5099,10000)**2<q(.260)
assert q(1.002)**2>q(1.003)
for h,s,budget in [(q(3.735),q(.243),q(.0029)),(q(4.275),q(.260),q(.00032))]:
    k=(q(1.003)+2*q(1.002)*q(.387)*root(h*s*s/((b+s)*(j-s)))+q(.387)**2*h/(1-s/j))/(C*(1-q(.72)/j))
    assert h+k*budget<q(4.35)
    print('coefficient upper thousandths',1+int(1000*k),'total upper millionths',1+int(10**6*(h+k*budget)))
# Core in bright/dark coordinates. Nonzero off-diagonal score.
s,d,u,w,a=q(.14),q(.01),q(.09),q(-.006),q(.007)
def test(n,b):
    j=1-b; C=b*j
    D=[1-s/j,1+s/b]
    V=[-d/j,d/b]
    D.append(sum(D)/2)
    V.append(a/C)
    weights=[j,b,2*C]
    core=sum(t*v*v/r for t,v,r in zip(weights,V,D))
    full=res=F(0)
    for k in range(n+1):
        z=(F(k,n)-b)/C
        prob=comb(n,k)*b**k*j**(n-k)
        for i,(t,v,r) in enumerate(zip(weights,V,D)):
            W=w if i<2 else 0
            assert r+u*z>0
            full+=prob*t*(v+W*z)**2/(r+u*z)
            res+=prob*t*(W-u*v/r)**2*z*z/(r+u*z)
    assert full-core==res>0
    return res
for n in (1,4,16,64,128):
    print('n and excess floor billionths',n,*(int(test(n,h)*10**9) for h in (b,F(1,n+1),F(1,(n+1)**2))))
