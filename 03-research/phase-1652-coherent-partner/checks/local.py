from fractions import Fraction as F
from math import comb,factorial
N=50000
a=F(99,100)
R=F(1,8)
tail=F(factorial(16)**2,9*comb(32,16)*33*16**33)+F(1,2**90)
eps=4*N*tail
eps+=2*N*F(1,10**12)
for j in (30,35,38,40,42,45,50):
    t=F(j,100)
    k=t*(2-t)
    g=k/(2-k)
    a=2*t/(2-k+t*t)
    f0=g+t*a
    lin=(k*(1-g*g)+(k-t*t)*a*a)/2+a*(1-g)*t/2
    p=t*t/8
    p0=1-t+p
    H=k/2+4*p0*p/(p0+p)+2*p
    assert p0+3*p+k/2==1
    for i in (10,12,14):
        R=F(i,100)
        r=R*F(1415,1000)
        B=max(2*t/(1-r*r),f0+lin*r+f0*r*r/(1-r))
        L=4/(N*B+20/R**2)-8*R**2*eps
        s=500
        v=F(1,4*s)
        U=((H+F(s,N))/H**2+(H+2*v+12*N*R**2*v**2)/(H-2*v)**2)/N+8*R**2*eps
        print(j,i,-(-B*10**6//1),L*10**9//1,-(-U*10**9//1),(1-U/L)*10**6//1)
