from fractions import Fraction as F
from math import factorial,comb
from itertools import product
a=F('.985');b=F('.005')
def mid(k):
 n=4*k
 return sum((-1)**(i+j)*comb(k,i)*comb(3*k,j)*max(0,F(k,2)-i*a-j*b)**(n-1) for i in range(k+1) for j in range(3*k+1))/factorial(n-1)
J=mid(4)/mid(2)**2
p=F('.04');s=F('.77');u=s/4;R=F('.4')
def g(v):return u*u*(1/v+2/(F('.5')-v)+p/(1-p))
def B(r):return max(g(u*(1-r)),g(s/2+p/4-u*(1-r)))
lower=4/(100000*p*(19*B(0)+16*B(R))/35+24/R**2)
e=F(1,2**18)
hi,lo=F('.981'),F('.979')
pu,pl=F('.0405'),F('.0395')
h=(1-lo)*F('.001')
V=hi**4*(pu*J+pu**2*(1-J)+16*e)+8*h+4*h*h
upperGain=hi**4*pu*J
lowerGain=lo**4*pl*J
m=(upperGain+lowerGain)/2
beta=(upperGain-lowerGain)/2+32*e
delta=lowerGain-16*e
t=5000*delta**2/(2*(V+2*delta/3))
fail=1/sum(t**k/factorial(k) for k in range(60))
upper=4*V/(95000*m*m)+R**2*(beta/m)**2+4*R**2*fail
assert lower>F('.00196') and upper<F('.00189')
assert fail<F(1,10**12)
print('lower floor and upper ceiling in billionths',int(lower*10**9),int(upper*10**9)+1)
print('calibration exponent floor',int(t))
