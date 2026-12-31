from fractions import Fraction as F
from math import factorial
t,c,p=F(12,1000),F(142,1000),F(7,10)
eps,delta=F(1,2000),F(1,1000)
L=F(103,100)
R=F(236,100)
assert R**2>F(89,16) and 1/(1-2*t)<L
m=(R-F(5,4))/2
assert 2*p*t*L*(2*(16*m+F(5,2))+16*(m+F(5,4))-F(5,2))/3<1-p
A=[F(i,1000) for i in (989,949,849,989)]
P=sum((x*y*z)**2 for x,y,z in zip(A,A[1:],[6,5,6]))/97
print('Minimal pair mass',P)
assert P>F(3,4)
k=2*(m+F(5,4))**2-2
def second(H,s):return (2+k*s-F(5,4)*H)/3-2*c*H/3+c*c
assert second(F(2,5),0)<F(51,100)
assert second(F(464,1000),F(1,4))<F(85,100)
assert t*L*(k+F(2,5)*(F(5,4)+6*c))/2<F(2,5)
for gap,V,e in [(c-F(2,15),F(51,100),eps),(F(464,3000)-c,F(85,100),eps+delta)]:
 b=p*(t*gap-L*t*t*V/2-t*L*R*e)
 print('Exponent',100000*b)
 assert b>0 and sum((100000*b)**j/factorial(j) for j in range(16))>20
# Independent explicit leak on 2 percent of signals.
lowermax=F(23,10)/2-F(5,8)+F(5,12)
drift=p*(F(98,100)*F(2,15)+F(2,100)*lowermax-c)
assert drift>0
h=2*100000*drift**2/F(4)**2
print('Spoof exponent',h)
