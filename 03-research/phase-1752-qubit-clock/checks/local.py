from fractions import Fraction as F
from itertools import product
from math import factorial
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def rot(v,k):
    x,y,z=v
    return [(x,y,z),(-y,x,z),(x,-z,y),(F(3,5)*x-F(4,5)*z,y,F(4,5)*x+F(3,5)*z)][k]
def step(v,p,sign=1):
    return tuple(F(a+sign*b,2) for a,b in zip(rot(v,p[0]),rot(v,p[1])))
def adj(v,p):
    return tuple(dot(v,step(e,p)) for e in basis[:3])
basis=[(1,0,0),(0,1,0),(0,0,1)]
basis.append((F(3,5),0,F(4,5)))
def cap(n):
    return n*F(n-1,n)**(n-1)
tested=0
for seq in product([(0,1),(1,2),(2,3),(3,0)],repeat=4):
    a=[basis[-1]]
    for p in seq:a.append(step(a[-1],p))
    b=[(0,F(3,5),F(4,5))]
    for p in seq[::-1]:b.append(adj(b[-1],p)[:3])
    b.reverse()
    m=dot(a[-1],b[-1])
    d=[]
    for i,p in enumerate(seq):
        v=dot(step(a[i],p,-1),b[i+1])
        d.append(v)
        A,B=dot(a[i],a[i]),dot(b[i+1],b[i+1])
        assert v*v<=(1-m*m)*B*(A-dot(a[i+1],a[i+1]))
        assert v*v<=(1-m*m)*A*(B-dot(b[i],b[i]))
    assert sum(d)**2<=cap(4)*(1-m*m)
    tested+=1
for n in range(1,101):
    assert n*n*F(1,n)*F(n-1,n)**(n-1)==cap(n)
print('noncommuting sequences',tested)
for n in (2,3,6,12):
    print('n, X cap, achieved trace per input', n,cap(n),(cap(n)+n-1)/n)
lo=sum(F(1,factorial(i)) for i in range(11))
hi=lo+F(12,11*factorial(11))
assert F(29242,10000)<4*lo/(1+lo)<4*hi/(1+hi)<F(29243,10000)
print('achievable risk constant between 2.9242 and 2.9243')
