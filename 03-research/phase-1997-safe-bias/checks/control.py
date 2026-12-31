from fractions import Fraction as Q
from math import factorial
r=Q(1,16)
s=sum(r**j/factorial(j) for j in range(11))
t=s+r**11/factorial(11)/(1-r/12)
lo,hi=[(q-1)/(q+1) for q in (s,t)]
assert 0<lo<hi<Q(1,20)
for b in (lo,hi):
    for i in range(4):
        u,x,y,z=[Q(i==j) for j in range(4)]
        result=tuple((a+d+2*f)/4 for a,d,f in zip((u,x,0,0),(u,0,y,0),(u,0,0,2*b*u)))
        assert result==(u,x/4,y/4,b*u)
a=Q(3,4)
print('bias',lo,hi)
print('quadratic coefficient',a*a*r/(4*hi),a*a*r/(4*lo))
