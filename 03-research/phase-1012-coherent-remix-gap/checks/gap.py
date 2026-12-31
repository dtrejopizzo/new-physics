from fractions import Fraction as F
eta=F(4,5)
a=F(1,32)
h=2*eta/(1+eta)
beta=eta/(2*(1-eta))
delta=1-(h+a*beta)/(1-a)
assert delta>0
g=F(9,10000)
f=16*g*g
cut=f*(1-a*a)/8
gain=min(f/2,4*cut**2*delta**2/eta**2)
assert gain>F(1,10**15)
print("interval radius",a,"residual fraction",delta)
print("Fisher gain lower",gain)
print("finite risk gap factor exceeds 1e-15 times squared blind minimax risk")
