"""Exact checks for one coherent response and four local displacements."""
from fractions import Fraction as F
from itertools import permutations
from math import isqrt

def check(b):
    if not b:
        raise ArithmeticError('tangent test')

def plus(*args):
    return [sum((p[i] for p in args if i<len(p)),F(0)) for i in range(max(map(len,args)))]

def times(a,b):
    r=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            r[i+j]+=x*y
    return r

def scale(c,a):
    return [c*x for x in a]

def deriv(a):
    return [i*x for i,x in enumerate(a) if i]

def shift(a):
    check(a[0]==0)
    return a[1:]

def integrate(a):
    return sum(x*(1-F(1,10)**(i+1))/(i+1) for i,x in enumerate(a))

def gram(a,b):
    return integrate(times(times([0,2],a),b))

def determinant(A):
    n=len(A)
    s=0
    for perm in permutations(range(n)):
        x=1
        for i,j in enumerate(perm):
            x*=A[i][j]
            if sum(k>j for k in perm[:i])%2:
                x=-x
        s+=x
    return s

def pd(A):
    check(A==list(map(list,zip(*A))))
    for i in range(1,len(A)+1):
        check(determinant([r[:i] for r in A[:i]])>0)

k=[0,1]
u=[0,0,1]
D=[1,0,0,0,F(1,4)]
c=times(times(k,[F(-1,10),1]),[1,-1])
g=times(c,c)
base=times(D,g)
raw=times(D,base)
# f'(k)/D, where f(k^2) = D^2 g.
df=plus(times(D,deriv(g)),scale(2,times(deriv(D),g)))
check(times(D,df)==deriv(raw))
v=[base,scale(F(-1,2),shift(df)),plus(scale(-1,df),scale(F(-1,2),shift(base))),times(u,base),times(k,base)]
G=[[gram(times(D,x),y) for y in v] for x in v]
pd(G)
p=G[0][0]/gram(raw,raw)
B=[[[*deriv(r)],[*deriv(times([0,0,F(1,2)],r))]] for r in v]
J=[[10*sum(integrate(times(a,b)) for a,b in zip(x,y)) for y in B] for x in B]
C=250
pd([[C*C*w-z for w,z in zip(row,col)] for row,col in zip(G,J)])
A=[[G[i][j]/G[0][0]-G[i][0]*G[0][j]/G[0][0]**2 for j in range(1,5)] for i in range(1,5)]
pd(A)
pd([[x-(A[i][i]/1500 if i==j else 0) for j,x in enumerate(row)] for i,row in enumerate(A)])
Q=10**9
def bounds(x):
    a=x*Q
    return a.numerator//a.denominator
def report(label,x,y=None):
    print(label,bounds(x),bounds(x if y is None else y)+1)
report("success",p)
for i in range(4):
    report("squared tangent "+str(i),A[i][i])
def radius(i,j):
    return isqrt(int(Q**2*(1-A[i][j]**2/(A[i][i]*A[j][j]))))
r=[radius(0,2),radius(1,3)]
early=2+F(sum(r),Q)
report("early",early,early+F(2,Q))
def poly(x):
    return determinant([[a*(1 if j<2 else -1)/A[j][j]-x*int(i==j)
                         for j,a in enumerate(row)] for i,row in enumerate(A)])
def root(a,b):
    a,b=F(a),F(b)
    s=poly(a)
    check(s*poly(b)<0)
    for _ in range(45):
        c=(a+b)/2
        if s*poly(c)>0:
            a=c
        else:
            b=c
    report("root",a,b)
    return a,b
roots=[root(x,y) for x,y in [('-1','-.01'),('-.01','0'),('0','.1'),('.1','1')]]
lo,hi=[2+sum(r[i] for r in roots[2:]) for i in range(2)]
report("late",lo,hi)
report("incident early",p*early,p*(early+F(2,Q)))
report("incident late",p*lo,p*hi)
report("incident advantage",p*(early-hi),p*(early+F(2,Q)-lo))
check(p*early>F('2.557') and p*hi<F('2.482'))
check(p*(early-hi)>F('.07578'))
check(1-p>0)
check(1-3000*F(1,4000)>0)
# At access cutoff 25000, score loss <= 72*1e-4.
bias=F(56,10000)
loss=72*F(C,25000)**2
threshold=F('2.515')
margin=min(p*early-loss-bias-threshold,threshold-p*hi-bias)
check(margin>F('.028'))
e=2*2000000*F('.028')**2/456
x=t=F(1)
for i in range(1,41):
    t*=e/i
    x+=t
check(F(1)/x<F('.0011'))
report("aperture score loss ceiling",loss)
print("PASS")
