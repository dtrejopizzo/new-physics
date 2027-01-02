from fractions import Fraction as F
eta,b,p=F(4,5),F(16,25),F(4,5)
w=eta**2/2
x,y=b*(2*p-1),2*b*p*(1-p)
a,c=w*w*eta*x*x/4,w*w*y*y/4
# sqrt(w*a/c)=eta*sqrt(eta/2)*x/y. Use a rational square root interval.
from math import isqrt
z=w*a/c
l=F(isqrt(int(z*10**24)),10**12)
assert l*l<=z<(l+F(1,10**12))**2
lo=min(F(1),1/(w+l+F(1,10**12)))
hi=min(F(1),1/(w+l))
H11,H22,H12=2-y*y/2,2-x*x/2,x*y/2
det=H11*H22-H12**2
A=w**3*x*x*H22/det+w*w*(eta-w)*x*x/2
B=w**3*y*y*H11/det+w*w*(1-w)*y*y/2
C=-w**3*x*y*H12/det
J=(A+B)/(A*B-C*C)
low=1/(a*hi)+1/(c*(1-w*lo))
high=1/(a*lo)+1/(c*(1-w*hi))
assert J<low and high-low<F(1,10**6)
print('path fraction ppm floor',int(lo*10**6))
print('ordered risk micro bounds',int(low*10**6),int(high*10**6)+1)
print('collective risk micro bounds',int(J*10**6),int(J*10**6)+1)
