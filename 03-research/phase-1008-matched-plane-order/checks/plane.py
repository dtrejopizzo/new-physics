from fractions import Fraction as F
from math import comb
def power(n):
    return [(-1)**(j//2)*comb(n,j//2) if j%2==0 else 0 for j in range(2*n+1)]
def diff(a):
    return [j*a[j] for j in range(1,len(a))]
def inner(a,b):
    return sum(F(2*x*y,i+j+1) for i,x in enumerate(a)
               for j,y in enumerate(b) if (i+j)%2==0)
u=power(1)
g=power(5)
v=g
for _ in range(4):
    v=diff(v)
from math import factorial
def mul(p,q):
    z=[0]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):
            z[i+j]+=x*y
    return z
def wave(p):
    return [inner(p,[0]*i+[1])*6**i*(-1)**(i//2)/factorial(i) if i%2==0 else 0 for i in range(40)]
U,V=wave(u),wave(v)
t=[0]*19
t[::6]=[1,-3,3,-1]
a=mul(U,t)
b=[F(x,100) for x in mul(V,t)]
def bern(p):
    n=len(p)-1
    for k in range(8):
        q=[sum(p[j]*comb(j,i)*k**(j-i)*F(1,8**j) for j in range(i,n+1)) for i in range(n+1)]
        for i in range(n+1):
            yield sum(q[j]*F(comb(i,j),comb(n,j)) for j in range(i+1))
assert 310*6**40<F(1,10**12)*factorial(40)
assert 2*inner(v,v)<310**2 and 2*inner(u,u)<4
for m in range(3):
    assert max(abs(x)+abs(y) for x,y in zip(bern(a),bern(b)))<2*6**m
    assert 310*6**(40-m)<F(1,10**10)*factorial(40-m)
    a,b=diff(a),diff(b)
def cert(a,b,lo,hi,klo,khi):
    e=F(1,10**8)
    S=inner(a,a)+inner(b,b)
    x,y,z,w=inner(U,a),inner(U,b),inner(V,a),inner(V,b)
    N,M=inner(u,u),inner(v,v)
    def limits(j):
        return sum((abs(val)+j*e)**2/norm for val,norm in [(x,N),(y,N),(z,M),(w,M)])
    assert min(map(abs,[x,y,z,w]))>e
    L,H=limits(-1),limits(1)
    D=x*w-y*z
    E=e*(abs(x)+abs(y)+abs(z)+abs(w)+2*e)
    assert D>E and S-e>1
    assert lo*(S+e)<1000*L and 1000*H<hi*(S-e)
    assert klo*N*M*H**2<4000*(D-E)**2 and 4000*(D+E)**2<khi*N*M*L**2
    print("H/S and k squared, bounds in thousandths",lo,hi,klo,khi)
cert(power(3),[0,0]+[12*t0 for t0 in power(3)],629,630,127,128)
cert(mul(U,t),[F(x,100) for x in mul(V,t)],861,862,204,205)
assert F(861*204,630*128)>F(217,100)
print("balanced Fisher ratio at zero above 217/100")
