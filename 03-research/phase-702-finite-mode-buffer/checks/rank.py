from fractions import Fraction as F
from math import factorial, lcm
n=80
assert 16*F(16**(n+1),factorial(n+1))<F(1,10**14)
def integral(i):
    return F(2,i+1) if i%2==0 else F(0)
def inertia(par,t):
    ids=list(range(par,n+1,2))
    G=[[integral(i+j) for j in ids] for i in ids]
    C=[[F((-1)**((i+j)//2+j)*8**(i+j+1),(i+j+1)*factorial(i)*factorial(j))
        if i+j<=n else F(0) for j in ids] for i in ids]
    def mul(A,B):
        return [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]
    M=mul(mul(G,C),G)
    H=[[x-t*y for x,y in zip(r,s)] for r,s in zip(M,G)]
    d=lcm(*(x.denominator for r in H for x in r))
    A=[[int(d*x) for x in r] for r in H]
    prev=1
    pos=0
    for k in range(len(ids)):
        pivot=A[k][k]
        assert pivot
        pos+=pivot*prev>0
        for i in range(k+1,len(ids)):
            for j in range(i,len(ids)):
                q,r=divmod(pivot*A[i][j]-A[i][k]*A[k][j],prev)
                assert not r
                A[i][j]=A[j][i]=q
        prev=pivot
    return pos
for t in (F(30,10**9),F(33,10**9)):
    counts=[inertia(p,t) for p in [0,1]]; assert counts==[6,6]; print(t,counts)
err=F(1,10**14)
tol=F(1,10000)
delta=F(4,7*4**7)
assert (F(30,10**9)+err)/F('3.14')<tol**2
assert (F(33,10**9)-err)*(1-delta)**2/F('3.15')>tol**2
assert (1-(2*F('3.15')/31)**2)/2>F('.30')
assert F('1.415')**2>2
eps=F('.001248')+F('1.415')*tol
mu=F('.187')
W=F(40,31)
tau=F(64,10**6)
bias=F(5,4)*(F(3,32768)+W*eps)
V=F(25,16)*W**2*(1+3*tau+tau**2)
risk=4*(V/(F('.9')*mu**2*50001)+10*bias**2/(F('1.9')*mu**2))
print("risk ppm ceiling",-(-risk*10**6//1))
assert risk<F('.01')
