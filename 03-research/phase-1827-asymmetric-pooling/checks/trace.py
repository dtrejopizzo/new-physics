"""Tensor Bernstein certificate using exact rational samples on a unit cube."""
from fractions import Fraction as F
from itertools import product
from math import comb
def poly(p,q,f):
    t=p+q
    m=p*p+q*q
    z=(p-q)**2
    a=13*t-3*m+20*z
    b=13*t-3*m-5*z
    return -F(45,200)*(t+f)*(3-t-f)*a*b+25*t*t*(3-f)**2*(a+b)+(f*(21-f)-30*t)*a*b
def transform(n):
    mat=[[F(comb(n,k)*i**k*(n-i)**(n-k),n**n) for k in range(n+1)]
         +[F(i==j) for j in range(n+1)] for i in range(n+1)]
    for i in range(n+1):
        mat[i]=[x/mat[i][i] for x in mat[i]]
        for j in range(n+1):
            if i!=j:mat[j]=[x-mat[j][i]*y for x,y in zip(mat[j],mat[i])]
    return [row[n+1:] for row in mat]
def cert(n):
    ns=(n,n,2)
    idx=list(product(*(range(k+1) for k in ns)))
    v={i:poly(*(F(x,y) for x,y in zip(i,ns))) for i in idx}
    for j,d in enumerate(ns):
        M=transform(d)
        v={i:sum(c*v[i[:j]+(k,)+i[j+1:]] for k,c in enumerate(M[i[j]])) for i in idx}
    assert min(v.values())==0
    corners=[i for i in idx if all(x in (0,y) for x,y in zip(i,ns))]
    assert {i for i in corners if not v[i]}=={(0,0,0),(0,0,2),(n,n,2)}
    print("Bernstein coefficients",len(v),"positive",sum(x>0 for x in v.values()))
    print("zero corners",[i for i in corners if not v[i]])
cert(6)
# Local Hermitian Gram in the basis diagonalizing the partner compression.
# Use diagonal Z and real X separately. The imaginary axis is a partner rephasing.
g,k=F(4,15),F(8,9)
def a(x,i,create):
    if ((x>>i)&1)==create:return x,0
    return x^(1<<i),(-1)**bin(x%(1<<i)).count('1')
def w(x):
    return F(2 if x&1 else 3,5)*F((1,2,2,0)[x>>1],5)
def score(x,z):
    if x>>1 not in (1,2):return x,0
    t=-1 if x&1 else F(2,3)
    return (x,t*(1 if x>>1==1 else -1)) if z else (x^6,t)
def C(x,i,z):
    y,t=a(x,i,0)
    y,u=score(y,z)
    b,r=score(x,z)
    b,s=a(b,i,0)
    if t*u and r*s:assert b==y
    return (y if t*u else b),t*u-r*s
def row(i,j,z):
    d={}
    for x in range(6):
        y,t=a(x,j,1)
        if w(y):
            b,s=C(y,i,z)
            if t*s:d[x,b]=d.get((x,b),0)+t*s*w(y)
        y,t=C(x,i,z)
        b,s=a(y,j,1)
        if t*s:d[x,b]=d.get((x,b),0)-t*s*w(x)
    return {h:v*(g/k if not i else 1) for h,v in d.items()}
def dot(d,e):
    return sum(v*(e.get((x,y),0)+e.get((y,x),0))/(w(x)+w(y))/g for (x,y),v in d.items())
for z in [False,True]:
    rows=[row(i,i,z) for i in (1,2,0)]
    gram=[[dot(r,s) for s in rows] for r in rows]
    assert gram==([[3,-2,F(1,2)],[-2,3,F(1,2)],[F(1,2)]*3] if z else [[F(1,2)]*3]*3),gram
    for i in (1,2):
        assert dot(row(i,0,z),row(i,0,z))==0
        assert dot(row(0,i,z),row(0,i,z))<=F(9,20)
    assert not dot(row(0,1,z),row(0,2,z))
print("local diagonal and swap Gram including vacuum OK")
eps=F(1,10000)
assert 16/(1-eps)<17
assert F(44,5)*4/(1-eps)**2<36
assert 53*eps<F(3,400)
print("imbalance costs fit trace slack")
