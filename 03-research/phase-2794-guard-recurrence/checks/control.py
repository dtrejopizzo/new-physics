from fractions import Fraction as F
from math import factorial as fac,comb
short= [[-1142387, -5383950, -9848994, -9115043, -4140589, -1110782, -1701081, -1984635, -289785, 925527, 395725, -441443, -528860, -75542, 460854, 446231, -276668, -615847, 69006, 591579, 77295, -442112, -124210, 259252, 89701, -112499, -22809, 27812, -31849, 381], [225284, -5004114, -9543275, 468692, 17088882, 17591642, 1755153, -7862796, -2237498, 5081191, 3824722, -1328803, -3422062, -1366715, 2119337, 2748741, -658830, -2924786, -386475, 2339559, 801977, -1510493, -705764, 801669, 374989, -343971, -51765, 105667, -152099, -24717]]

raw=[]
for x in short:
    y=x[:]
    for k in (0,1):
        i=len(y)
        y.append(-sum(F((-1)**((i-j)//2)*(2*j+3)*x[j],2*i+3) for j in range(k,len(x),2)))
    assert all(sum((-1)**(j//2)*(2*j+3)*y[j] for j in range(k,len(y),2))==0 for k in (0,1))
    raw.append(y)
def hull(raw,depth):
    m=len(raw[0])+1
    cols=[[x+y for x,y in zip(v+[0,0],[0,0]+v)] for v in raw]
    def coeff(v,r,k):
        return sum(v[n]*(-1)**((r-n)//2+n+j)*comb(n,j)**2*comb(m-n,k-j) for n in range(r,m+1,2) for j in range(max(0,k+n-m),min(n,k)+1))
    points=[tuple(F(coeff(v,r,k),10**7*comb(m,k)) for v in cols for r in range(2)) for k in range(m+1)]
    def energy(P):
        return sum(sum(x*y for x,y in zip(u,v))*F(comb(m,i)*comb(m,j),(2*m+1)*comb(2*m,i+j)) for i,u in enumerate(P) for j,v in enumerate(P))
    def split(P):
        L=[];R=[]
        while P:
            L.append(P[0]);R.append(P[-1])
            P=[tuple((x+y)/2 for x,y in zip(u,v)) for u,v in zip(P,P[1:])]
        return L,R[::-1]
    for _ in range(depth-4):points=split(points)[1]
    blocks=[points]
    for _ in range(4):blocks=[p for q in blocks for p in split(q)]
    return [energy(p)*F(800,1001*2**depth) for p in blocks[::-1]]
from math import isqrt
def root(x):
    return F(isqrt(x.numerator*10**24//x.denominator),10**12)
b=F(7,2)
eps=F(7,10000)
l=F(65,10**7)
mass=hull(raw,10)
r=F(1,64)
value=root(sum(mass))
def bound(err):
    return (value-eps-(root(r)+F(1,10**12))*err)/(b*(root(r**3/3)+F(1,10**12)))
assert value>F(65778,10**6)
print('terminal norm millionths lower',int(value*10**6))
for n,target in [(3,1648),(8,1646),(12,1597),(14,1425),(15,1185),(16,691)]:
    a=32/F(n)-r
    # n(r+a) <= 32 keeps every sample in the guard.
    assert n*(r+a)<=32
    h=bound((2**n-1)*l/root(a))
    assert h>F(target,100)
    print('bank cap',n,'peak hundredths lower',int(100*h))
for omega,target in [(10,1635),(20,1598),(30,1481),(40,1085)]:
    tests=[]
    for n in range(2,12):
        for i in range(1,150):
            a=F(i,10000)
            assert n*(r+a)<=32
            tests.append((bound((2**n-1)*l/root(a)+b*((r+a)*omega)**n),n,i))
    h,n,i=max(tests)
    assert h>F(target,100)
    print('generator cap',omega,'peak hundredths lower',int(100*h),'order',n,'spacing units',i)
