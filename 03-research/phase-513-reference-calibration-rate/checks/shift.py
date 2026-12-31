from fractions import Fraction as F
from math import isqrt
def root(v):
    return F(isqrt(v.numerator*10**16//v.denominator)+1,10**8)
L=256
gamma=F(16,15)
P=F(22,7)
p=F(314,100)
m,n=10000,40000
assert 2*(m+n)==100000
slope=2*p/3-(2*P)**3/320-2*P/L**2
assert slope>F(13,10)
R=15
count=sum((3 if i==1 else 2)*(1+2*(R//i)) for i in range(1,R+1))
linear=root(4*gamma**2*count/n+F(4,(R+1)**2)+F(8,L**2))+F(1,(R+1)**2)
for rms in (F(0),F(1,50),F(1,20)):
    # root-sum-square variance plus squared bias
    pilot=root(4*gamma**4/m+(P**2*rms**2/3)**2)/slope
    risk=linear+2*P*pilot+2*P**2*rms**2
    print(int(1000*rms),int(pilot*10**6)+1,int(risk*10**6)+1)
    assert risk<F(4,10)
