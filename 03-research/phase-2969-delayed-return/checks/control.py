from fractions import Fraction as Q
L=rho=Q(99,100)
D=Q(5,2)
assert D**2*L>6
D1=D*(120+6*Q(22,7))
A=D
S1=D1+A**3/2
G=D+A
G1=D1+S1+A*(A*A/2+A*D)
B=Q(71,10)
assert B*B>2*rho*G*G
S2=B/G*G1+B**3/2
assert S1<360 and S2<1250
u=L*(1+rho)/2
assert u>Q(985,1000)
print('intensity floor',u,'peak upper',B,'slew upper',S1,S2)
