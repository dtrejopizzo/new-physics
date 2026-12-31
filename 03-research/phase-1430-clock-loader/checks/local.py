from fractions import Fraction as F
from math import comb, factorial
assert comb(32,16)*9>2**32
pi=F(22,7)
eps=F(1,10**10)
assert 6*(pi/10)**16*10**7<360
assert 6*(16*pi*(pi/10)**15+198*pi*(pi/10)**16)*10**7<27000000
h=F(1,512)
assert (1-30*h)**(-16)<3 and 34*pi*h<1
assert 18**2/h<420**2
assert 3**2*2/h<=96**2
slope=(164*pi+160)*420+2/h*(5*420+5*96)
assert slope+420**3/2<41000000
assert sum(F(1,factorial(i)) for i in range(7))**7>10**(3)
assert sum(F(7,3)**i/factorial(i) for i in range(9))>10
risk=F(155433,10**9)+F(3,2)*300000*eps/25
assert risk*100<99*F(160365,10**9)
eps2=F(1,10**14)
risk2=F(155433,10**9)+F(3,2)*300000*eps2/25
assert risk2*100<97*F(160365,10**9)
print(420,41000000,70,risk,98,risk2)
