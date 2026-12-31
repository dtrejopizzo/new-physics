from fractions import Fraction as F
from math import factorial
b=F(1,10**9)
assert 2*10**12*F(101,100)+4*b<2**42
assert 2*10**12<5*431*10**9
assert 40*F(2**43,2**74)<20*b
assert 40*F(16,2**37)<9*b
assert 38*101+2400<6400<90*99-2400
assert 78+10<89<100-10
tail=2*F(4,40)**16*(1+F(40,15))
assert 58*tail<F(2,10**12)
omega=32*10**6
assert omega*2**42<F(2,100)*2**73
x=omega*(F(101,100)*38+4)*b
y=omega*(F(99,100)*90-4)*b
t=F(53,100)
assert 1-x*x/6-F(2,100)>t+F(13,100)
assert 1/y+F(2,100)<t-F(13,100)
z=4000*F(13,100)**2/2
fail=57/sum(z**j/factorial(j) for j in range(90))+tail
assert fail<F(2,10**12)
assert F(44,7)*2**31<13500000000
print('periodic qubits per shot',57*74+37)
print('random arm qubits per shot',57*4000+37)
print('random total failure upper attounits',int(fail*10**18)+1)
