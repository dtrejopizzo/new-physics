from math import atan2, cos, sin, sqrt
from random import Random
r=range(4)
def adj(a):return [[a[j][i].conjugate() for j in r] for i in r]
def mul(a,b):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def add(a,b,x=1,y=1):return [[x*a[i][j]+y*b[i][j] for j in r] for i in r]
I=[[int(i==j) for j in r] for i in r]
def polar(a):
    b=add(a,I,1/sqrt(sum(abs(x)**2 for row in a for x in row)),0)
    for _ in range(60):
        c=mul(adj(b),b)
        if max(abs(c[i][j]-I[i][j]) for i in r for j in r)<1e-13:break
        b=mul(b,add(I,c,1.5,-.5))
    return b
def extremes(u,z):
    a=[[((u[i][j]+u[j][i])*z.conjugate()).real/2 for j in r] for i in r]
    v=[row[:] for row in I]
    for _ in range(40):
        w,i,j=max((abs(a[i][j]),i,j) for i in r for j in range(i))
        if w<1e-14:break
        h=.5*atan2(2*a[i][j],a[j][j]-a[i][i])
        for rows in (a,v):
            for row in rows:
                x,y=row[i],row[j]
                row[i],row[j]=cos(h)*x-sin(h)*y,sin(h)*x+cos(h)*y
        a[i],a[j]=[cos(h)*x-sin(h)*y for x,y in zip(a[i],a[j])],[sin(h)*x+cos(h)*y for x,y in zip(a[i],a[j])]
    l,_,_,k=sorted(r,key=lambda i:a[i][i])
    return [[z*(v[i][k]*v[j][k]-v[i][l]*v[j][l]) for j in r] for i in r]
# left multiplication by quaternion i and j
J=[[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]]
K=[[0,0,-1,0],[0,0,0,1],[1,0,0,0],[0,-1,0,0]]
T=add(J,K,.5,.5j)
rng=Random(224)
for t in (1/3,1,3,10):
    for run in range(3):
        u=polar([[rng.random()+1j*rng.random() for j in r] for i in r])
        for step in range(100):
            w=add(add(extremes(u,1),extremes(u,1j)),T,1,t)
            u=polar(w)
        print(t,run,round(sum(mul(adj(u),w)[i][i].real for i in r)-2-2*sqrt(1+t*t),10))
