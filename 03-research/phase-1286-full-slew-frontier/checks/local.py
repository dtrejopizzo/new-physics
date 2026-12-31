from fractions import Fraction as F
from math import comb
p=F(22,7)
q=F(1,50000)
assert F(8,3)*p**4<17**2 and F(8,3)*p**2<6**2
assert 20*q/289>F(1,16)**5 and 224**2>1/q
assert max(F(34*224,20),320,9)+256<637
assert 637**2+832**2<1050**2
loss=q+16*p**4/(3*100**4)
b=F(26,10**6)
assert loss<b and (1-b)**6>F(99984,100000)
assert comb(6000,9)*(12*b)**9<F(1,400)
assert 400*sum(comb(6000,k)*201**(6000-k) for k in range(9))<202**6000
print('A=8 D=1050 band=[4,204] loss <=',loss,'retention > .99984, tails < 1/400')
