from fractions import Fraction as F
d=F(2,1000)
eps=d/(F(1,4)-d)
assert eps==F(1,124)
for x in range(16):
    orbit={x^m for m in range(16) if bin(m).count('1')%2==0}
    assert len(orbit)==8 and all(bin(y).count('1')%2==bin(x).count('1')%2 for y in orbit)
low=(F(99,100)**2*F(3,16)-2*eps)**2/(F(37763253,200000000)+eps)
high=(F(1,8)+eps)/2
assert low>2*high
print(low,high,low/high,1-d*d)
