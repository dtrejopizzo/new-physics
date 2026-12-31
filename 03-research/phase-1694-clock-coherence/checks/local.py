from fractions import Fraction as F
from math import factorial
# Angular areas in multiples of pi, times in ps.
def area(t,o,s):
    return s*t*t/4 if s*t<=2*o else o*(t-o/s)
O,S=F(1,20),F(1,200)
for a,t in [(1,F(30)),(F(1,8),F(10)),(F(1,2),F(20))]:
    assert area(t,O,S)==a and area(t-F(1,100),O,S)<a
    print("area/pi",a,"minimum ps",t)
def visibility(x):
    assert 0<=x<=1
    f=lambda k:sum((-x)**j/factorial(j) for j in range(k+1))
    lo,hi=f(11),f(12)
    return lo*10**8//1,F(hi*10**8).__ceil__()
for T in (20000,200000):
    for g in (1,45):
        print("T2 ps",T,"gaps",g,"visibility times 10^8",*visibility(F(50*g,T)))
