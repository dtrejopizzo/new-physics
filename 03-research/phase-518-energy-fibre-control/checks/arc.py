from fractions import Fraction as F
d=16
g=F(16,15)
pi=F(22,7)
def sinc_lower(t):
    x=(pi*t)**2
    return 1-x/6+x*x/120-x**3/5040
# sinc decreases on [0,pi]. Use monotonicity of the polynomial
# in squared argument instead to allow 22/7 > pi.
assert F(1,60)**2 < 4*F(1,6)*F(3,5040)
lower=F(1,d)
for k in range(1,d):
    r=F(k,d)
    lower+=F(2*(d-k),d*d)*max(0,sinc_lower(r))*(1-r)/g
passive=F(2,d)
print('success lower millionths',int(lower*10**6))
print('passive upper millionths',int(passive*10**6))
print('difference lower millionths',int((lower-passive)*10**6))
# Bounded launch offset 1/10 and independent .8 survival per electron
factor=1-(pi*F(1,5))**2/2
robust=F(1,d)+F(16,25)*factor*(lower-F(1,d))
print('robust success lower millionths',int(robust*10**6))
print('robust difference lower millionths',int((robust-passive)*10**6))
assert robust-passive>F(18,100)
