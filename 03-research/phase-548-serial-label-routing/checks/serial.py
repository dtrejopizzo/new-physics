from fractions import Fraction as F
from math import factorial as f,ceil
pi=F(22,7)
g=F(61,10**7)
b,m=600000,150000
B=b+m-1
assert 15*(F(998,2000)-F(1001,16000))/2**20>g
x=pi/(4*m)
y=F(314,100)*g
h=F(18,10**6)
assert 1-x*x/2>(1-y*y/2+y**4/24)*(1+h*h/2+h**4)
exp=sum((2*b*h)**j/f(j) for j in range(65))
eps=2*pi*pi/exp
L=30*pi*(2*B)+2
tau=L+10**6
assert tau<400000000
def error(t,gap,step,beta,n):
    c=sum(F(f(n+j),2**j*f(j)*f(n-j))*3*beta**(n-j)*(F(t,32*gap))**j for j in range(n+1))
    return 4*c*(F(1,gap)**n+F(1,step*(n-1)*gap**(n-1)))
es=error(tau,800000,60,2000,8)
er=error(50000,25000,F(3,16),200,8)
print('kernel upper ppb',ceil(10**9*eps))
print('filter upper e-15',ceil(10**15*max(es,er)))
print('total ppb',ceil(2779+10**9*(16*eps+8*max(es,er))))
print('signal and reference steps',4*B+50000,ceil(F(100000*16,3)))
assert 10**6-tau*F(1,3200)>800000
assert 10**6+tau*F(72,32000)<2000000
assert F(27,32)*50000-2>25000 and 100000-F(37,32)*50000>25000
assert eps<F(9,10**9) and max(es,er)<F(4,10**12)
assert F(2779,10**9)+16*eps+8*max(es,er)<F(3,10**6)
assert max(4*B+50000,ceil(F(100000*16,3)))<4000000
assert 1+1+255+256==513
assert F(2764,100)**2<64*12 and F(3636,100)**2>64*20
assert (F(444,100)/F(5956,100))**2<1-F(997,1000)**2
