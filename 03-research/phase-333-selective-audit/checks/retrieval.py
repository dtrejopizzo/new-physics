from fractions import Fraction as F
n=50000
q=F(3,100)
a=F(1006,1000)
b=4-3*a
c=a-(a-b)/q
err=F(1,100)
assert 0<c<b<1<a and (1-q)*a+q*c==b
assert 3*a+b==4
w=(1-err)/a+err/b
wrong=(1-q)/a+q/c
assert wrong>1/b
l=(1-err)/b+err*wrong
assert l>w
print('factors',a,b,c)
d=F(45,1000)
p=F(325,10000)+F(17,9000)
beta=angle=F(1,5)
pos=F(99,100)**2*F(7071,10000)*(1-angle**2/4-angle**2/(16*beta))
neg=F(99,100)**2*F(7072,10000)*beta
mean=(1-2*d)*pos-d*neg
assert mean>F(61,100)
u=F(805,1000)
M=u*w+(1-u)*l
print('inverse factor upper ppb',1+int(M*10**9))
assert n*d==2250
bad=2*(1+p*F(3,10))**n/F(13,10)**2250
cap=1800
excess=(1+q*F(1,5))**n/F(6,5)**cap
# Upper bound M^n by exp(-n(1-M))
from math import factorial
x=n*(1-M)
assert x>0
miss=10**9/sum(x**i/factorial(i) for i in range(100))
total=F(101,100)*miss+101*bad+excess
assert F(99,100)*10**9>4**14
print('upper per trillion: defects, excess, inverse, with coherence',*[1+int(y*10**12) for y in (bad,excess,miss,total)])
