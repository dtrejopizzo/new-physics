from fractions import Fraction as F
from math import factorial
def tail(t):
    return 1/sum(t**k/factorial(k) for k in range(65))
pi=F(22,7)
K,B=700000,20
eps=8*(2*pi*B+2*pi*pi)/K
L=6*(F(3,2)*(B+F(3,2)+pi)+3)/K
def delta(p,r):
    assert r*r>=p
    return 16*eps+8*p+8*(r+2*pi*L)**2
d=delta(0,0)
rho=F('1.415')*delta(F('.003'),F('.055'))+2*d
assert 2*d<F('.054') and rho<F('.163')
n=15000
risk=(F(384,n)+rho*rho)/F('2.25')+8*tail(F(n,4)/(192+F(28,3)))
assert risk<F('.024')
assert tail(F('4.8'))<F('.009')
assert tail(F(25))+tail(4500*F('.30')**2/32)<F('.000004')
assert 6*(n+1600)==99600
print('pilot score error below .027, mismatch below .163, risk below .024')
print('audit false acceptance below .009 for p >= .003, electrons',6*(n+1600))
