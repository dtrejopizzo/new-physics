from fractions import Fraction as Q
from itertools import product
from math import prod
t,h=Q(9,10),Q(1,20)
a,b=(t+h)*(1-h),(1-t-h)*h
c,p,w=t*t,a*a+b*b,(a+b)**2
assert a-b==t and c<p<w
print("contrast, logical mass, pair mass",c,p,w)
print("classical minimax error at unit radius",(1-c/2)/2)
for mass in (p,w):
    print("Fisher trace, Petz error",c*c/mass,(1-c*c/(2*mass))/2)
count=0
for m in (2,3,4):
    for z in product([Q(i,8) for i in range(9)],repeat=m):
        prob=(prod(a*x+b*(1-x) for x in z)+prod(b*x+a*(1-x) for x in z))/2
        gap=prob**2-(a+b)**(2*m)*prod(x*(1-x) for x in z)
        assert gap>=0 and (gap==0)==all(x==Q(1,2) for x in z)
        count+=1
print("angle grids checked",count)
