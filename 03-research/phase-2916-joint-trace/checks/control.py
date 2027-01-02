from fractions import Fraction as F
from math import factorial,comb
from itertools import product
a=F('.985');b=F('.005')
def mid(k):
 n=4*k
 return sum((-1)**(i+j)*comb(k,i)*comb(3*k,j)*max(0,F(k,2)-i*a-j*b)**(n-1) for i in range(k+1) for j in range(3*k+1))/factorial(n-1)
J=mid(4)/mid(2)**2
assert F('.60')<J<F('.77')
T=32768
e=F(1,2**18)
assert 16*F(985,970)/(3*F(T,800))**6<e**2
p=F('.04')
c=q=F('.98')
eta=c*q
h=(1-c)*F('.001')
slope=eta**2*(p*J-16*e)
var=q*q*(c*c*(p*J+p*p*(1-J)+16*e)+8*c*h+4*h*h)
paid=F('.95')*slope*slope/var
upper=F('.45')*p
print('J fraction',J,'paid Fisher lower millionths',int(10**6*paid),'ratio lower percent',int(100*paid/upper))
assert paid>F('1.2')*upper
print('slope floor, variance ceiling in millionths',int(slope*10**6),int(var*10**6)+1)
assert paid>F('1.24')*upper
z=F(2)/(1-e)
assert 8*z<17 and 8*z*(15*F(22,7)+F(4,T))+F(17**3,2)<3300
