from fractions import Fraction as F
def atan(x,n):
    return sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n+1))
p,P=F(31415,10000),F(31416,10000)
assert p<16*atan(F(1,5),15)-4*atan(F(1,239),4)
assert P>16*atan(F(1,5),14)-4*atan(F(1,239),5)
e=F(1,125)
s=F(36056,10000)
assert s*s>13
gamma=(1-2*(1+s)/(3*p))/2
margin=(gamma-e/p)/3-e/p
assert margin>0 and F(997634,10**6)+2*e/p**2<1
assert 2*P+e-4<F(23,10)
x=p-F(23,10)
assert x-x**3/6>F(23,40)
assert 4-p<1 and (1-(4-p)**2/2)*4>1
print('lower millionths: gap, stability',int(gamma*10**6),int(margin*10**6))
print('slew upper millionths',-(-((F(997634,10**6)+2*e/p**2)*10**6)//1))
