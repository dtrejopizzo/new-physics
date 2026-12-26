"""Finite output protocol. Rational rounding and statistical bounds."""
from fractions import Fraction as Q
from math import factorial

def check(b):
    if not b:
        raise ArithmeticError("event certificate")

# Midpoint substitutes within 1e-12 of target.txt and witness.txt.
rows = [[".94828809798251",".05890923473006"],[".18488393083392","-.26724416616963"]]
inverse = [["-8.21170442426684","0","2.73096069226009"],
           ["5.03846336141219","4.60240715392294","2.06899881982682"],
           ["5.03846336141219","-4.60240715392294","2.06899881982682"],
           ["-6.54811538376778","0","-5.65799441234412"]]
weights=[".13592943127883",".29233159524086",".29233159524086",".27940737823946"]
dy=["0",".10863880210464","-.10863880210464","0"]
(a,b),(c,d)=[list(map(Q,t)) for t in rows]
v=Q(11,100)
w=(a*a+b*b+c*c+d*d)/5
u=[2*(a*b+c*d)/5,(b*c-a*d)/5,(a*a+c*c-b*b-d*d)/5]
check(abs(w-Q(".201664425388815"))<Q(1,10**12))
check(abs(2*u[1]-Q(".105726333165294"))<Q(1,10**12))
M=2**20
counts=[]
for vec in inverse:
    t=w+v*sum(Q(i)*j for i,j in zip(vec,u))
    k=round(M*t)
    check(0<k<M and abs(Q(k,M)-t)+Q(20,10**12)<Q(1,10**6))
    counts.append(k)
print('binary cutoffs 11 10 01 00',*counts,'of',M)
for s in (1,-1):
    ideal=w+s*v*u[1]
    actual=sum((Q(x)+s*Q(y))*k/M for x,y,k in zip(weights,dy,counts))
    check(abs(ideal-actual)<Q(1,10**6))
    print('label',s,'ideal %.10f rounded %.10f'%(ideal,actual))
print('difference %.10f'%(2*v*u[1]))
check(2*v*u[1]>Q(1162,100000))
def exp_low(x):
    return sum(x**i/factorial(i) for i in range(48))
check(4/exp_low(Q(2*1000000,500**2)) < Q(14,10000))
check(56/exp_low(Q(2*20000000,2000**2)) < Q(26,10000))
print('two sign cells 1000000 each, sampling tail < 0.0014')
print('four calibration cells 20000000 each, TV tail < 0.0026')
check(2*(Q(1,500)+Q(1,4000)+Q(1,10**6))<Q(451,100000))
check((Q(115554,10**6)-Q(4,1000))/(1+Q(4,1000))>v)
print('cross-check recalibrated at TV <= 0.002 and v=0.11')
print('PASS')
