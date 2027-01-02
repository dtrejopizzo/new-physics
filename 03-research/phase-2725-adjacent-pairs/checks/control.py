from fractions import Fraction as F
N=100000
r=F(1,15000)
q=F(399,1000)
m=q+q*q/3
assert (2*q*(1-q)+F(8,3)*q*q)/2==m
assert F(8,3)*(3+r*r)/2==4+4*r*r/3
assert 9*N*(m-F(3,10))**2/16>100
upper=(4+4*r*r/3)*(1/m+8/(9*F(3,10)*N*m*m))+N*r*r+2*N*F(3,20)**2/2**100
print(upper,1-upper/F(935,100))
assert upper<F(886,100)<F(888,100)
