from fractions import Fraction as F
e=F(1,1000)
delta=F(21,10)*e
M=32768
W=F(588,10000)
assert W/(2*(F(3,100)-4*F(3,10000)/3))*delta/2>e
assert F(42,10)*4*M*delta/(2*W*F(99,100))<15000
def exponent(n):
    return n*n*delta**4/(18*M)
x=exponent(10**8)
assert x<1 and x/(1-x)<4*F(36,100)**2
x=exponent(100000)
assert x/(1-x)<4*F(1,1000)**2
assert 2*100000*6*F(1,10000)*delta**2<F(24,1000)**2
K=900001
n=10**12
D=e**2/4
assert 4*(4*(2+1350*e/2)/(n*D)+2*(8*K+4*K*D)/(n*(n-1)*D**2))<F(1,10)
print("direct necessary above 100000000; sufficient 1000000000000")
print("augmented 100000-pair TV below .025")
