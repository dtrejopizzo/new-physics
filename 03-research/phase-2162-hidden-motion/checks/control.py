from fractions import Fraction as F
from math import isqrt
K=3141
L=F(4,10**10)
T=K*380
a=L*T/2
print('duration ns, peak ppm',T,a*10**6)
weight=sum((L*380*min(i+1,K-i))**2 for i in range(K))
for r in (F(0),F(1,20),F(3,20)):
    # 2*(1-sqrt(1-r^2)) <= 2*r^2/(2-r^2)
    sq=2*r*r/(2-r*r)*F(11,7)**2*187*F(37,6)*weight
    tv=F(isqrt(sq*10**18//1)+int(sq>0),10**9)
    print(r,'TV upper',tv,'success ppm upper',int((1+tv)*500000)+1,
          'absolute risk ppm floor',(1-tv)*a*10**6//1)
    assert tv<F(624,10000)
