from fractions import Fraction as F
from math import isqrt, factorial
N=40000
n=N//2
R=F(15,100)
e=F(98,100)
q=e*F(99,100)
l=F(47,100)
u=1-l
G=F(494,1000)
def root(x):
    return F(isqrt(x*10**30//1)+1,10**15)
lo,hi=F(65,100),F(68,100)
assert 1-hi>2*R
S=F(1,2)+2*u*(1-e)/e+F(1,2)*F(6,100)**2
T=(1-lo)*S+F(4,3)*hi*(1-e)/(2*e)
A=1-lo/3
den=2*q*q*e*l*u*lo
sp=root(1/(8*e*e))
sk=1/q
sz=root(q*q*(1+hi)/4)
ss=(sz+F(1,5)*q*q*e*(sk/2+F(12,100)*hi*sp))/den
sg=F(34,100)*sp+u*u*F(50,49)*ss
for m in (1000,2000,3000,4000,5000):
    center=F(N,N-2*m)*2*(A+2*T/G**2)/q**2
    full=center+F(N,m)*R*R*sg**2/G**2
    print(m,'pilot pairs, scaled center and ball upper thousandths',int(center*1000)+1,int(full*1000)+1)
    if m==3000: assert full<F(674,100)
