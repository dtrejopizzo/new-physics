from fractions import Fraction as F
from math import comb,factorial
d=F(1,1250)
a=1-d
# elementary bounds for sin^4 normalization, derivative and fractional power
C2=F(256,comb(8,4))
assert C2<4 and 16*F(22,7)**2*C2*F(27,256)<64
assert 16*F(22,7)**2*F(7,5)<15**2 and C2<F(7,5)**4
assert (48*d)**2 < (48*3*d)**3
assert 8**2 < 283**2*d
assert d*6**4>1 and 15**2*6/a<37**2
assert 48**3<336**2 and a*49>48
assert sum(F(7)**j/factorial(j) for j in range(30))<1250
assert sum(F(8)**j/factorial(j) for j in range(30))>1250
assert F(1105,10000)/(F(999,1000)*a)<F(112,1000)
assert F(1105,10000)*d/a<F(1,10000)
assert F(112,888)<F(36,100)**2
assert F(36,100)*619+F(26,10)**3/2<232
tail=F(2,128)**8+1/sum(F(64)**j/factorial(j) for j in range(65))
tv=400000*tail
assert tv<F(2,10**9)
assert F(850,2*31*256)**2<F(3,1000)
print('stream distance upper trillionths',tv*10**12//1+1)
for T,P,hi,lo in [(80,741,2305,2335),(110,516,1205,1233)]:
 # Mismatch bound via sqrt(P/1e6)<.028
 extra=2*F(111,100)*(2*F(28,1000)*F(1,1000)+F(1,10**6))
 upper=F(hi,100000)+extra+8*tv
 lower=F(lo,100000)-8*tv
 assert upper<lower
 print(T,'risk millionths',upper*10**6//1+1,lower*10**6//1)
