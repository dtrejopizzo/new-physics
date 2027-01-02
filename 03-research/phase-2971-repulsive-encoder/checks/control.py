from fractions import Fraction as Q
from math import factorial,comb
def lower(x,N):
    return sum(x**j/factorial(j) for j in range(N+1))
a=Q(1,200)
assert 4**16 < 9*comb(32,16)
tv2=400000*(9*Q(8,64)**32+1/lower(Q(64),120))
assert tv2<Q(1,10**16)
L=(256+16)*Q(22,7)
assert 600*(L+9/a+9/(2*a*a))<110000000
s=Q(707,1000)*Q(97,100)*(1-a)**6*Q(98,100)**2*Q(799,800)
t,h,c=Q(16,1000),Q(30,1000),Q(33,1000)
n,m=55000,15000
p=4/lower(n*t*t/2,20)+12/lower(m*h*h/2,20)+4/lower(c*c/(2*(Q(1,n)+Q(1,m))),20)
assert p+Q(1,10**8)<Q(1,20)
assert s>Q(63,100) and 2*c*c < (Q(83,1000)*(s-2*h))**2
assert s*Q(85,100)-2*t>Q(1,2)
print('slope lower',s,'TV < 1e-8, joint failure < .05, radius < .083')
print('per lane peak <= 600, slew <= 110000000 in normalized units')
