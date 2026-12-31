from fractions import Fraction as F
p=F(99999,100000)
s,t=F(1249,10000),F(1251,10000)
r=F(1,200)
A,B=F(992,1000),F(484,100)
M=775
assert p*p*(1-t*t)>A*A
assert max(abs(1-64*z*z) for z in (s,t))<F(2,1000)
assert 64*r*(F(2,1000)+64*t*r*62*t*r/A)/(p*s)<F(12,1000)
assert 64*t*r<F(41,1000)
assert (1-t*t)**63>F(608,1000)**2
assert 64*p*F(999,1000)*s*F(608,1000)*(1-(63*t*r/A)**2/2)>B
assert 64*A*r+B*F(12,1000)<F(4,10)
assert B*F(53,1000)<1 and B*F(41,1000)<F(1,5)
D=64*A*A+B*B
V=((1-A*A)*F(4,10)**2+(1-p*p))/(128*p)+(1-F(999,1000)**2)/200
L=2*(p**64*M*D)**2/(M*D+M*M*V)/100000
U=F(4,3)*(1+r*r)/(1-r*r)**2
print('trace x 1e6, lower floor and upper ceil',int(L*10**6),-int(-U*10**6//1))
assert L>U
