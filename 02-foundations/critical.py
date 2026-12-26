"""Certified active set for the full crossed-pulse Gram. Python integers only."""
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
S=10**80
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
    for n in range(1,91):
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
    check(0<x<99*S//100 and 0<wt<S)
    rule.extend([(x,wt),(-x,wt)])
for n in range(32):
    check(abs(sum(F(x,S)**n*F(w,S) for x,w in rule)-F(1+(-1)**n,n+1))<F('1e-65'))

def integrate(b,c):
    a=S//125
    edges=sorted([S//10,S,S//10+b,S//10-b,S+b,S-b]+
                 [root(z+h) for z in (S//100,S) for h in (a,-a)])
    A=[[0]*16 for _ in range(8)]
    for left,right in zip(edges,edges[1:]):
        count=1+(right-left)//(S//1000)
        for m in range(count):
            l=left+(right-left)*m//count
            r=left+(right-left)*(m+1)//count
            check(S//10000<r-l<=S//1000)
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

A=integrate(fix('.065'),fix('2'))
Q=10**45
N=214
J=range(8)
act=[0,1,2,3,4,7,12,13,14,15]
p=[2,2,2,2,4,5,4,4,5,5]
tri=[(i,j) for i in J for j in range(i,8)]
off=[(i,j) for i,j in tri if i!=j]
def gr(i,j):
    return (F(A[i][j]*Q,S**3)/norm).__floor__()
target=[gr(i,j) for i,j in tri]+[gr(i,j+8) for i,j in off]+[0]*150
def unpack(z):
    R=[[0]*8 for i in J]
    T=[[0]*8 for i in J]
    for (i,j),v in zip(tri,z):
        R[i][j]=R[j][i]=v
    for (i,j),v in zip(off,z[36:]):
        T[i][j]=v
        T[j][i]=-v
    b=iter(z[144:])
    X=[z[64+8*k:72+8*k] for k in range(10)]
    Y=[[0 if i==h else next(b) for i in J] for h in p]
    return R,T,X,Y
def form(z):
    R,T,X,Y=unpack(z)
    out=[sum(x[i]*x[j]+y[i]*y[j] for x,y in zip(X,Y)) for i,j in tri]
    out+=[sum(y[i]*x[j]-x[i]*y[j] for x,y in zip(X,Y)) for i,j in off]
    b=[]
    for x,y,s,h in zip(X,Y,act,p):
        for i in J:
            a=Q//8 if i%2==((s>>(3-i//2))&1) else 0
            out.append(sum(R[i][j]*x[j]-T[i][j]*y[j] for j in J)-a*x[i])
            if i!=h:
                b.append(sum(R[i][j]*y[j]+T[i][j]*x[j] for j in J)-a*y[i])
    return out+b
def jac(z):
    # The exact increments have no squared term in any Y variable.
    base=form(z)
    cols=[]
    for i in range(N):
        zz=z[:]
        zz[i]+=1
        row=[a-b for a,b in zip(form(zz),base)]
        if i>=64:
            zz[i]-=2
            row=[(a+b-c)//2 for a,b,c in zip(row,base,form(zz))]
        cols.append(row)
    return cols
def residual(z):
    return [a-Q*b for a,b in zip(form(z),target)]

def approximate_inverse(cols):
    rows=[list(row)+[Q*int(i==j) for j in range(N)] for i,row in enumerate(zip(*cols))]
    for k in range(N):
        idx=max(range(k,N),key=lambda i:abs(rows[i][k]))
        rows[k],rows[idx]=rows[idx],rows[k]
        pivot=rows[k][k]
        check(pivot!=0)
        tail=[t*Q//pivot for t in rows[k][k+1:]]
        rows[k][k:]=[Q]+tail
        for i,row in enumerate(rows):
            c=row[k]
            if i!=k and c:
                row[k:]=[0]+[a-c*t//Q for a,t in zip(row[k+1:],tail)]
    return [row[N:] for row in rows]

z=json.loads(Path(__file__).with_suffix('.json').read_text())
check(len(z)==N and all(isinstance(a,int) for a in z))
check(max(map(abs,residual(z)))<Q*Q//10**40)
C=jac(z)
B=approximate_inverse(C)
check(max(sum(map(abs,row)) for row in B)<1500000000*Q)
sparse=[[(i,a) for i,a in enumerate(col) if a] for col in C]
for i,row in enumerate(B):
    check(sum(abs(sum(row[k]*a for k,a in col)-(Q*Q if i==j else 0))
              for j,col in enumerate(sparse))<Q*Q//10**12)
print("214 real equations, residual below 1e-40, inverse norm bound 1.5e9, defect below 1e-12")
radius=Q//10**12
check(F(1,10**12)+1500000000*40*F(radius,Q)<F('.061'))
check(1500000000*(F(1,10**22)+F(1,10**32)+F(1,10**40))<F('.16')*F(radius,Q))

def positive(M):
    check(M==list(map(list,zip(*M))))
    last=1
    while M:
        x=M[0][0]
        check(x>0)
        M=[[(x*v-row[0]*u)//last for u,v in zip(M[0][1:],row[1:])] for row in M[1:]]
        last=x

R,T,X,Y=unpack(z)
for s in range(16):
    indices=list(J)
    if s in act:
        h=p[act.index(s)]
        check(X[act.index(s)][h]>Q//5000+radius)
        indices.remove(h)
    H=[[R[i][j]-(16*radius+(Q//8 if i%2==((s>>(3-i//2))&1) else 0))*(i==j)
        for j in indices] for i in indices]
    L=[[T[i][j] for j in indices] for i in indices]
    positive([a+[-b for b in c] for a,c in zip(H,L)]+[c+a for a,c in zip(H,L)])
# Independently check full input rank on the same perturbation set.
R,T,_,_=unpack(target)
for i in J:
    R[i][i]-=Q//10**8
positive([a+[-b for b in c] for a,c in zip(R,T)]+[c+a for a,c in zip(R,T)])
print("six full slacks positive and ten positive principal compressions")
print("active rank-one strings",*act)
print("PASS critical path count 10")

# Uniform local score gaps and curvature of the optimal classical record.
# The true signal row is conjugated. Absolute squares do not depend on that choice.
Q2=Q*Q
def component(i,j,k):
    a,b=X[i][k],Y[i][k]
    c,d=X[j][k],Y[j][k]
    return a*c+b*d,b*c-a*d,radius*(abs(a)+abs(b)+abs(c)+abs(d)+2*radius)
def price(i,k):
    return 2*k+((act[i]>>(3-k))&1)
def diff(i,j,l,m,axes):
    re=im=e=0
    for k in axes:
        a,b=price(i,k),price(j,k)
        if a!=b:
            u,v,w=component(l,m,a)
            x,y,z=component(l,m,b)
            re+=u-x
            im+=v-y
            e+=w+z
    return re,im,e
small=Q2
for i in range(10):
    for k in range(4):
        a=price(i,k)
        u,_,w=component(i,i,a)
        x,_,z=component(i,i,a^1)
        small=min(small,u-x-w-z)
check(F(small,8*Q2)>F('1e-11'))
def curvature(counts):
    lo=hi=F(0)
    for axes in [(0,2),(1,3)]:
        for i in range(10):
            for j in range(i):
                a,_,e=diff(i,j,i,i,axes)
                b,_,f=diff(j,i,j,j,axes)
                if not e+f:
                    continue
                x,y,h=diff(i,j,i,j,axes)
                den=counts[j]*a+counts[i]*b
                tol=counts[j]*e+counts[i]*f
                check(den>tol)
                lo+=F(counts[i]*counts[j]*(max(0,abs(x)-h)**2+max(0,abs(y)-h)**2),8*Q2*(den+tol))
                hi+=F(counts[i]*counts[j]*((abs(x)+h)**2+(abs(y)+h)**2),8*Q2*(den-tol))
    return lo,hi
base=curvature([1]*10)
print('ten-path coefficient at 1e-9',int(base[0]*10**9),int(base[1]*10**9)+1)
extra=[curvature([1+int(i==j) for i in range(10)]) for j in range(10)]
print('eleven-path coefficient at 1e-9',int(max(a for a,b in extra)*10**9),int(max(b for a,b in extra)*10**9)+1)
print('possible best split strings',*(act[i] for i,(a,b) in enumerate(extra) if b>=max(u for u,v in extra)))
check(F('.017590482')<base[0]<=base[1]<F('.017590483'))
check(F('.020945932')<max(a for a,b in extra)<=max(b for a,b in extra)<F('.020945933'))
check([act[i] for i,(a,b) in enumerate(extra) if b>=max(u for u,v in extra)]==[12,15])
print('PASS leading coefficients')
