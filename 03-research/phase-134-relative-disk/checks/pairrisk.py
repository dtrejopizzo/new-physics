from fractions import Fraction as F
d=F(99,100)**2
vals=[1+F(7,16)*x*y-F(1,4)*(x*x+y*y) for x in range(-4,5) for y in range(-4,5)]
assert min(vals)==-14 and max(vals)==1
R=F(1,6)+F(4,100)**2
assert 72*R/25000<F(221,10000)**2
assert 4*15*(1-d)/25000<F(70,10000)**2
risk=(F(291,10000)/d**2)**2
assert risk<F(1,1000)
print('range',min(vals),max(vals),'risk upper bound',risk)
