from fractions import Fraction as F
from math import factorial
L=13041
period=80
latency=2*(L-1)+36+2
assert latency==26118 and (latency+period-1)//period==327
for offset in range(-8,9):
    assert 0<2*offset+18<36<period
for i in range(-2,3):
    for t in (0,36):
        assert abs(period*i+18-t)>16
    if i:
        assert abs(period*i)//2>16
time=2*(period*99999+latency)
assert time==16052076
H=2*100000*(L-1)
assert sum(F(H,10**9)**k/factorial(k) for k in range(8))>10
n=1800
assert sum(F(9**k,factorial(k)) for k in range(22))>8000
assert F(613,1000)**2>F(3,8) and 42**2<n
D=F(2,8000)+8*(1/(2*n*F(33,100)**2)+2*F(613,1000)/(F(23,100)**3*n*42))
base=F(97,100)*F(999,1000)*(1-D-F(1,1000))*F(4,5)*F(899,1000)*F(3,4)
score=base-F(2*H,10**12)-F(8*time,10**10)
assert score>F(48,100)
print('duration in T',time,'hops',H,'mean lower',score)
