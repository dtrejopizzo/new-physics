from fractions import Fraction as F
from itertools import product
a=F('1.37')
assert a*a>8*F('.7')/3 and a*F(22,7)<F('4.31')
assert 2*(F('4.31')+a**3/2)**2<64
assert F('.92')*(1-F('.28')**2/4)>F('.9')
bits=list(product(range(2),repeat=2))
def chi(a,b):
    return (-1)**sum(x*y for x,y in zip(a,b))
for b,c in product(bits,repeat=2):
    assert sum(chi(a,b)*chi(a,c) for a in bits)==4*(b==c)
N,m=100000,5000
n=N-m
L=F('.9')
err=F('.002')
w=(1-F('.995')**2)/2
v=(1-L*L+2*err+(F(N*N+m*m,n*(N-1))-1)*L*(1-L))/m
assert v<F('.0064')**2
M=2*(F(56,625)+F('.005'))*625
assert M==F('118.25')
risk=(M/n+(F('.0064')+err+w)**2)/(L-w)**2
assert risk<F('.00179')<F('.00194')
print('reference variance bound',v)
print('risk upper',risk)
print('relative reduction lower',1-risk/F('.00194'))
