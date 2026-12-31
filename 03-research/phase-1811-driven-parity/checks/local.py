from fractions import Fraction as F
from itertools import product
from math import factorial
# Raw vector coordinates are (a+b sqrt(2))/2 for eight phases.
points=[(2,0,0,0),(0,1,0,1),(0,0,2,0),(0,-1,0,1)]
points+=[tuple(-x for x in p) for p in points]
def leq(a,b):
    return a<=0 and (b<=0 or 2*b*b<=a*a) or a>0 and b<0 and a*a<=2*b*b
attain=0
for signs in product((-1,1),repeat=8):
    a,b,c,d=[sum(s*p[i] for s,p in zip(signs,points)) for i in range(4)]
    # squared unnormalized length <= 16 + 8 sqrt(2)
    x=a*a+2*b*b+c*c+2*d*d-64
    y=2*(a*b+c*d)-32
    assert leq(x,y)
    attain+=int(x==y==0)
assert attain==8
upper=F(1,4)+F(1415,8000)
assert F(1415,1000)**2>2
local=2*upper**2
gauss=F(1,8)
signal=F(9,10)*(F(19,20)*(1-2*F(1,5)**2))**4
eps=F(3,50)
threshold=F(11,25)
assert max(local,gauss)+eps<threshold<signal-eps
n=50000
x=n*eps**2/16
failure=8/sum(x**i/factorial(i) for i in range(50))
risk=64/(n*signal**2)
def up(x):
    return -(-x*10**9//1)
print('maximizing deterministic local patterns',attain)
print('local, Gaussian upper ppb',up(local),up(gauss))
print('signal lower ppb',int(signal*10**9))
print('two-block failure, chord risk upper ppb',up(failure),up(risk))
assert failure<F(11,100000) and risk<F(1,200)
