from fractions import Fraction as F
tau,h,a,v,u=map(F,['.195','.99','.79','.14','.055'])
b=a*F('.19'); e=F(1,10**9)
assert (1-h)**2*u/(4*v)<h*(1-h)
S=10**22
def masses(n,p):
    i,j=p.numerator,p.denominator-p.numerator
    m=(n+1)*i//(i+j)
    w=[0]*(n+1)
    w[m]=S
    for k in range(m,0,-1):
        w[k-1]=w[k]*k*j//((n-k+1)*i)
    for k in range(m,n):
        w[k+1]=w[k]*(n-k)*i//((k+1)*j)
    return w,sum(w)
def tv(n,p):
    x,s=masses(n,p)
    y,t=masses(n,p*h)
    d=F(sum(abs(i*t-j*s) for i,j in zip(x,y)),2*s*t)
    err=F(n*(n+1),S)
    return d-err,d+err
from functools import cmp_to_key
M,N=20000,80000
target=tv(N,b)[0]-2*N*e
p0,P0=masses(M,h*tau)
p1,P1=masses(M,tau)
def interval(u):
    v=tau-u
    x,X=masses(N,h*v)
    y,Y=masses(N,h*v+(1-h)*u)
    # Sort rounded signal pairs by decreasing likelihood y/x.
    z=[(i,j) for i,j in zip(x,y) if i+j]
    z.sort(key=cmp_to_key(lambda a,b:a[0]*b[1]-b[0]*a[1]))
    xs=[0];ys=[0]
    for i,j in z:
        xs.append(xs[-1]+i);ys.append(ys[-1]+j)
    acc=0
    for i,j in zip(p0,p1):
        if i+j==0:continue
        A,B=i*P1*Y,j*P0*X
        l,r=0,len(z)
        while l<r:
            k=(l+r)//2
            if B*z[k][1]>A*z[k][0]:l=k+1
            else:r=k
        acc+=B*ys[l]-A*xs[l]
    val=F(acc,P0*P1*X*Y)
    err=F(M*(M+1)+N*(N+1),S)
    return val-err,val+err
for x in [u,F('.075'),F('.08'),F('.085'),F('.09'),F('.0975'),F('.098'),F('.1')]:
    lo,hi=interval(x)
    print(x,'TV ppm',int(10**6*lo),int(10**6*hi)+1,'gap ppm',(10**6*(target-hi)//2))
assert interval(u)[1]<F('.321811')
assert (target-interval(tau/2)[1])/2>F('.004496')
left,right=97500,98000
while right-left>1:
    mid=(left+right)//2
    lo,hi=interval(F(mid,10**6))
    if hi<target-2*F('.003845'):
        left=mid
    elif lo>target-2*F('.003845'):
        right=mid
    else:
        raise ArithmeticError('insufficient enclosure')
print('certificate crossing ppm',left,right)
