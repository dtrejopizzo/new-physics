from fractions import Fraction as F
from math import comb,isqrt
def atan(x,n):
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))
pi0=16*atan(F(1,5),10)-4*atan(F(1,239),11)
pi1=16*atan(F(1,5),11)-4*atan(F(1,239),10)
l=sum(2*F(1,3)**(2*j+1)/(2*j+1) for j in range(25))
u=l+3*F(1,3)**51
def score(c):
    g=[1,c,-c]
    C=[F(0)]*6
    for i,x in enumerate(g):
        for j,y in enumerate(g):
            for k in range(j+1):
                n=i+k+1
                for h in range(n+1):
                    C[j-k+h]+=F(x*y*comb(j,k)*comb(n,h)*(-1)**h,n)
    assert sum(C)==0
    def value(t):
        I=[t]
        for j in range(1,6):
            I.append(F(1,j)-I[-1])
        return sum(x*y*(I[i]+I[j])/(i+j+1) for i,x in enumerate(C) for j,y in enumerate(C))/C[0]**2
    return min(value(l),value(u)),max(value(l),value(u))
for c in (0,1,2,3,4,5,6,8,10):
    a,b=score(c)
    print(c,isqrt(10**12*8*a//pi1),isqrt(10**12*8*b//pi0)+1)
assert 8*score(2)[0]/pi1>F(1238096,10**6)**2
assert 8*score(0)[1]/pi0<F(1226630,10**6)**2
assert 8*u/pi0<F(1329,1000)**2
assert F(1238096,10**6)**2>3*F(714,1000)**2
assert 6*F(3,10)**2<F(3,4)**2
