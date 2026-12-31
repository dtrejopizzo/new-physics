from fractions import Fraction as F
from math import factorial as f,ceil
pi=F(22,7)
M=2**22
a=M//10
B=10*(a-1)
assert B<M
assert F(7,16)*F(99,100)*M*15/2**20>25
assert F(1,15)-F(64,1000)>F(1,2**20)
eps=2*F(M,2*a*25)**20*(1+F(25,19))
print('wrong weight upper e-15',ceil(eps*10**15))
length=30*pi*B+2
tau=length+10**6
assert tau<400000000
assert 10**6-tau*F(1,100*32)>800000
assert 10**6+tau*F(72,1000*32)<2000000
def error(t,g,step,beta,n):
    c=sum(F(f(n+j),2**j*f(j)*f(n-j))*3*beta**(n-j)*(t/(32*F(g)))**j for j in range(n+1))
    return 4*c*(F(1,g)**n+F(1,step*(n-1)*g**(n-1)))
es=error(tau,800000,60,2000,8)
er=error(10**6,500000,F(3,16),200,6)
assert max(es,er)<F(1,10**12)
signal=2*B+ceil(F(3000000,60))
ref=ceil(F(2000000*16,3))
print('delays signal and reference',signal,ref)
print('router width',256*257)
print('aggregate new error upper ppb',ceil((8*eps+8*max(es,er))*10**9))
assert eps<F(5,10**14)
assert 2600*max(signal,ref)<28117600550
assert (F(31999,1000)**2<1024-64*F(1,2**24)
        and F(32063,1000)**2>1024+4)
assert 8*eps+8*max(es,er)<F(1,10**10)
