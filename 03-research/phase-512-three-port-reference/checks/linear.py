from fractions import Fraction as F
from math import isqrt
def root(v):
    return F(isqrt(v.numerator*10**14//v.denominator)+1,10**7)
m=50000
L=256
M=1
for R in range(8,21):
    count=sum((3 if i==1 else 2)*(1+2*(R//i)) for i in range(1,R+1))
    v=F(4*count,m)*F(16,15)**2
    bias=F((1+M**2)**2,(R+1)**2)+F(8*M*M,L*L)
    print(R,count,int((root(v+bias)+F(1,(R+1)**2))*10**6)+1)
assert F(2,5)/3/2+1==F(16,15)
assert F(4*277,m)*F(16,15)**2+F(4,18**2)+F(8,L**2)<(F(198,1000)-F(1,18**2))**2
