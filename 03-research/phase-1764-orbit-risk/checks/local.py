from fractions import Fraction as F
from math import isqrt
w=[1,2,3,4,4,3,2,1]
D=sum(x*x for x in w)
def r(k,v):
    return sum(F(x*y,D)*v**bin(i^(i+k)).count('1') for i,(x,y) in enumerate(zip(w,w[k:])))
n=250
R=F(1,10)
k=100
m2=R**2/(2*(k+2))
m4=3*m2*R**2/(2*(k+3))
m6=5*m4*R**2/(2*(k+4))
J=2*k*(k+1)/((k-1)*R**2)
L=4/(100000*F(4,3)*(1+3*R**2/((k+2)*(1-R**2)**2))+2*J)
p,q,u=F(7999,10000),F(8001,10000),F(99999,100000)
c=F(624,625)
s2=1-c*c
s=F(isqrt(int(s2*10**20)),10**10)
t=s+F(1,10**10)
assert s*s<=s2<=t*t
C=1-(1-c)*F(sum((2*i-7)**2*x*x for i,x in enumerate(w)),D)
V=n*q+n*n*q*q*(49*(1-c))**2*m2
A=1-q*(1-c)
B=1-2*q*s2
H=(n*q*t/A)**2/6
assert H*R**2<1 and (2*c*n*q*t*R/B)**2<12
for epochs,N,M in [(2,250,198),(3,166,198)]:
    for v in [F(999,1000),F(997,1000)]:
        for eps in [F(1,10000),F(1,2000)]:
            lam=1-2*eps
            a=p*u*lam
            tail=8/(1+N*a*a*F(85,800)/1000)**1000
            angle=q/(2*N*a*a)-F(1,8*N)+2/(N*N*a**2)+(8*q*q+32*F(1,N))/(N*N*a**4)+2*tail
            assert M%epochs==0 and 2*M*n+2*epochs*N<=100000
            low=lam*r(1,v)*n*p*u*s*A**(n-1)
            high=r(1,F(1))*n*q*t*(1-p*(1-c))**(n-1)
            T=(1-r(2,v)*B**n)/2+r(2,F(1))*(1-2*p*s2)**n*(2*c*n*q*t/B)**2*m2/4-low**2*(m2-2*H*m4)
            Z=88000
            gain=M*(n*q+19*high)/Z
            assert gain<1
            d=Z-M*(n*a*C+19*low)*(1-angle)
            h=M*19*low*H
            U=2*(M*(V+361*T)+d*d*m2+2*d*h*m4+h*h*m6)/Z**2+4*gain**2*m2*angle/epochs
            alpha=F(1,100)
            U+=2*gain*m2*alpha**2
            err=(n*q*t*alpha)**2
            assert 8*m4/3<F(15,100000)**2 and U<F(49,10000)**2
            bias=F(3,2)*M*19*err*F(15,100000)/Z
            W=U+2*F(49,10000)*bias+bias*bias+2*M*361*5*err*2*m2/Z**2
            print(epochs,v,eps,-int(-W*10**9//1),int(L*10**9))
