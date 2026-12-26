"""Fixed-point integration and integer matrix bounds for translated packets."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from math import isqrt
import json
from runpy import run_path
from contextlib import redirect_stdout
from io import StringIO

with redirect_stdout(StringIO()):
    lib=run_path(str(Path(__file__).with_name('cross.py')))
check,gram,raw,scale,shift,deriv,report=[lib[k] for k in
    'check gram raw scale shift deriv report'.split()]
norm=gram(raw,raw)
df=scale(F(1,2),shift(deriv(raw)))
check(norm>F('1e-6') and gram(df,df)<F('12.25')*norm)
check(raw[:2]==[0,0] and gram(raw[2:],raw[2:])<F('6.25')*norm)
g=scale(F(1,2),deriv(df))
check(100*gram(g,g)<170**2*norm)
for b,hmax in [(F('.006'),600),(F('.065'),160000)]:
    k=F('.1')
    y=k-b
    a=k/y
    r=b/(4*k*y*y)
    first=a*F('3.5')+r
    second=a*a*170+4*a*r*F('3.5')+r*(1/(2*k*y)+1/(y*y))+r*r
    check(second+first+F('.5')<hmax)
S=10**50
def fix(x):
    return int(F(x)*S)
def mul(x,y):
    return x*y//S
def div(x,y):
    return x*S//y
def sq(x):
    return mul(x,x)
def root(x):
    return isqrt(x*S)
def shape(k):
    if not S//10<k<S:
        return 0
    return sq(mul(mul(k,k-S//10),mul(S-k,S+sq(sq(k))//4)))
def phase(x):
    check(abs(x)<=S*2)
    r=t=S
    j=0
    for n in range(1,61):
        t=mul(t,x)//n
        if n%2:
            j+=(-1)**(n//2)*t
        else:
            r+=(-1)**(n//2)*t
    return r,j

# Only the checked moments matter, not convergence of the node initializer.
rule=[]
for t in [95,282,458,618,756,866,945,989]:
    x=t*S//1000
    for _ in range(12):
        a,b=S,x
        for n in range(2,17):
            a,b=b,((2*n-1)*mul(x,b)-(n-1)*a)//n
        slope=div(16*(a-mul(x,b)),S-sq(x))
        x-=div(b,slope)
    wt=div(2*S,mul(S-sq(x),sq(slope)))
    check(0<x<S and 0<wt<S)
    rule.extend([(x,wt),(-x,wt)])
for n in range(32):
    check(abs(sum(F(x,S)**n*F(w,S) for x,w in rule)-F(1+(-1)**n,n+1))<F('1e-40'))

def integrate(b,c):
    a=S//125
    edges=sorted([S//10,S,S//10+b,S//10-b,S+b,S-b]+
                 [root(z+h) for z in (S//100,S) for h in (a,-a)])
    A=[[0]*16 for _ in range(8)]
    for left,right in zip(edges,edges[1:]):
        count=1+(right-left)//(3*S//1000)
        for m in range(count):
            l=left+(right-left)*m//count
            r=left+(right-left)*(m+1)//count
            check(0<r-l<=3*S//1000)
            for x,w in rule:
                k=(l+r+mul(r-l,x))//2
                u=sq(k)
                weight=div(mul(mul(r-l,w),k),S+sq(u)//4)
                v=[shape(root(max(0,u-h))) for h in (a,-a)]
                v.extend(mul(shape(k-h),root(div(max(0,k-h),k))) for h in (b,-b))
                vr=v[:]
                vi=[0]*4
                for arg in (mul(c,u),k//4):
                    t,j=phase(arg if k<=S else 0)
                    re,im=mul(shape(k),t),mul(shape(k),j)
                    vr.extend([re,re])
                    vi.extend([im,-im])
                for i in range(8):
                    for j in range(i,8):
                        A[i][j]+=weight*(vr[i]*vr[j]+vi[i]*vi[j])
                        A[i][j+8]+=weight*(vr[i]*vi[j]-vi[i]*vr[j])
    return A

q=10**14
I=range(16)
def real(M):
    check(len(M)==8 and all(len(row)==8 for row in M))
    return [[M[i%8][j%8][int(i//8!=j//8)]*(-1 if i<8<=j else 1)
             for j in I] for i in I]
def pd(B):
    check(B==list(map(list,zip(*B))))
    prev=1
    while B:
        x=B[0][0]
        check(x>0)
        B=[[(x*z-row[0]*y)//prev for z,y in zip(row[1:],B[0][1:])] for row in B[1:]]
        prev=x
def adjust(B,h):
    return [[B[i][j]+h*(i==j) for j in I] for i in I]
def game(ids,witness,U,t):
    Y,M=witness
    def hermitian(M):
        H=real(M)
        check(all(abs(H[i][j]-H[j][i])<=2 for i in I for j in I))
        return [[int(F(H[i][j]+H[j][i],2)) for j in I] for i in I]
    Y=adjust(hermitian(Y),10000)
    M=[adjust(hermitian(z),10000) for z in M]
    n=len(M)
    check(n==2**len(ids))
    denom=q+20000*n
    pd([[denom*(i==j)-sum(z[i][j] for z in M) for j in I] for i in I])
    blank=F(sum(q*q-min(t[2*k:2*k+2]) for k in ids),2*q*q*len(ids))
    lower=0
    scale0=2*len(ids)*q*q
    for E,s in zip(M,product((0,1),repeat=len(ids))):
        pd(E)
        ix=[2*k+a for k,a in zip(ids,s)]
        R=[[sum(U[i][k]*U[j][k]+U[i][k+8]*U[j][k+8] for k in ix) for j in I] for i in I]
        pd([[Y[i][j]*(scale0//q)-R[i][j] for j in I] for i in I])
        lower+=sum(E[i][j]*R[i][j] for i in I for j in I)
    err=F('4e-6')
    lo=blank+F(lower,2*denom*scale0)-err
    hi=blank+F(sum(Y[i][i] for i in I),2*q)+err
    check(0<hi-lo<F('9e-6'))
    report('raw '+str(ids),lo,hi)
    return lo,hi
data=json.loads(Path(__file__).with_suffix('.json').read_text())
check(len(data)==2)
for h,(u,*games) in enumerate(data):
    print(['matched','crossed'][h])
    A=integrate(fix(['.006','.065'][h]),fix(['.18','2'][h]))
    U=real(u)
    G=[[sum(row[i]*row[j] for row in U) for j in I] for i in I]
    pd(G)
    for i in range(8):
        for j in range(i,8):
            for k in (j,j+8):
                check(abs(F(G[i][k],q*q)-F(A[i][k],S**3)/norm*(-1 if k>=8 else 1))<F('5e-14'))
    t=[G[i][i] for i in range(8)]
    check(all(0<x<q*q for x in t))
    a,b,c=[game(ids,w,U,t) for ids,w in zip([(0,2),(1,3),(0,1,2,3)],games)]
    early=[(x+y)/2 for x,y in zip(a,b)]
    report('early',*early)
    report('gain',early[0]-c[1],early[1]-c[0])
    check(early[0]>c[1])
    if not h:
        margin=min(early[0]-F('.0001')-F(1200,25000**2)-F('.521916'),F('.521916')-c[1]-F('.0001'))
        check(margin>F('.000055') and 2*1200000000*margin**2>7)
    if h:
        margin=min(early[0]-F('.0001')-F(320000,25000**2)-F('.631'),F('.631')-c[1]-F('.0001'))
        check(margin>F('.007') and 2*80000*margin**2>7)
print('PASS translated packets')
