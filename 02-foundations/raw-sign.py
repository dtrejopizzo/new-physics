"""Exact checks for raw guessing. Integer matrix pairs use scale 10^12."""
import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path
from math import isqrt

d=run_path(str(Path(__file__).with_name('cross.py')))
G,A,D,v,times,gram,p,plus,scale,check,report=[d[k] for k in
    'G A D v times gram p plus scale check report'.split()]
U,t,*games=json.loads(Path(__file__).with_suffix('.json').read_text())
q=10**12
check(all(y==0 for row in U for x,y in row))
u=[[x for x,y in row] for row in U]
for i in range(4):
    for j in range(4):
        a=F(sum(row[i]*row[j] for row in u),q*q)
        r=F(4,q)
        check(a>r and A[i][j]>0 and (a-r)**2<A[i][j]**2/(A[i][i]*A[j][j])<(a+r)**2)
    b=plus(v[i+1],scale(-G[i+1][0]/G[0][0],v[0]))
    m=(1/p+gram(times(D,b),times(D,b))/A[i][i]/G[0][0])/2
    c=gram(times(D,b),times(D,v[0]))/G[0][0] if i<2 else F(0)
    a=F(isqrt(int(A[i][i]*q**4)),q*q)
    for s in (0,1):
        for h in (a,a+F(1,q*q)):
            check(abs(1/(m+(-1)**s*c/h)-F(t[i][s],q))<F(1,q))
    print('transmission pair at scale 1e12',*t[i])

I=range(10)
def real(M):
    check(len(M)==5 and all(len(row)==5 for row in M))
    R=[[M[i%5][j%5][int(i//5!=j//5)]*(-1 if i<5<=j else 1)
        for j in I] for i in I]
    check(R==list(map(list,zip(*R))))
    return R
def pd(B):
    prev=1
    while B:
        x=B[0][0]
        check(x>0)
        B=[[(x*z-row[0]*y)//prev for z,y in zip(row[1:],B[0][1:])] for row in B[1:]]
        prev=x
def adjust(B,h):
    return [[B[i][j]+h*(i==j) for j in I] for i in I]
def game(ids,witness):
    Y,M=witness
    Y=adjust(real(Y),100)
    M=[adjust(real(z),100) for z in M]
    n=len(M)
    check(n==2**len(ids))
    denom=q+200*n
    pd([[denom*(i==j)-sum(z[i][j] for z in M) for j in I] for i in I])
    blank=F(sum(q-min(t[k]) for k in ids),2*q*len(ids))
    lower=0
    scale0=4*len(ids)*q**3
    for E,s in zip(M,product((0,1),repeat=len(ids))):
        pd(E)
        R=[[0]*10 for _ in I]
        for k,a in zip(ids,s):
            z=[q]+[0]*9
            for j in range(4):
                z[1+j+5*(k>=2)]=(-1)**a*u[j][k]
            iz=[-x for x in z[5:]]+z[:5]
            for i in I:
                for j in I:
                    R[i][j]+=t[k][a]*(z[i]*z[j]+iz[i]*iz[j])
        pd([[Y[i][j]*(scale0//q)-R[i][j] for j in I] for i in I])
        lower+=sum(E[i][j]*R[i][j] for i in I for j in I)
    err=F('1e-7')
    lo=blank+F(lower,2*denom*scale0)-err
    hi=blank+F(sum(Y[i][i] for i in I),2*q)+err
    check(0<hi-lo<F('4e-7'))
    report('raw '+str(ids),lo,hi)
    return lo,hi

a,b,c=[game(ids,w) for ids,w in zip([(0,2),(1,3),(0,1,2,3)],games)]
early=[(x+y)/2 for x,y in zip(a,b)]
report('early',*early)
report('gain',early[0]-c[1],early[1]-c[0])
cut=F('.8889')
margin=min(early[0]-F('.0003')-cut,cut-c[1]-F('.0001'))
check(margin>F('.00265') and 2*500000*margin**2>7)
print('PASS raw decision')
