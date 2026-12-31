from fractions import Fraction as F
d=F(99,100)**2
R=F(1,6)+F(4,100)**2
v=144*R*(F(1,16668)+F(4,33332))
assert v<F(67,1000)**2
assert 4*15*(1-d)/25000<F(7,1000)**2
risk=F(74,1000)**2/d**4
assert risk<F(6,1000)
print('uses',2*(16668+33332),'risk below',risk)
