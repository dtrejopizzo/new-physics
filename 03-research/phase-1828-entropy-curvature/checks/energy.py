"""Exact rational controls for AM–AN, not a numerical optimizer."""
from fractions import Fraction as F
a=F(13,10)
g=F(5,3)*F(694,1000)
v=F(16,25)
margin=a*a-2*g*v*a+v-F(25,24)*(g*a*a-2*a+1)
assert margin==F(128729,3600000)>0
count=0
for q in [F(1,5),F(3,5),F(9,10)]:
    for lam in [F(1,10),F(1,2),F(9,10)]:
        a=1+lam*q
        for n in [50,100,1000,10**6]:
            s=F(1,n)
            odds=s**3*a**2/(q**3*(1-lam*s)**2)
            p=odds/(1+odds)
            V=1/((1-p)*s-p*q)
            A=V*(1-p)*s
            B=V*p*q
            assert A-B==1 and B>0
            assert (1-p)*s**3/(1-lam*s)**2==p*q**3/a**2
            assert A/(2*s)+B/(2*q)==V/2
            assert V/2+B/(2*s)+A/(2*q)<=n
            count+=1
print("pencil margin lower bound",margin)
print(count,"exact canonical, energy and pointer controls passed")
