from fractions import Fraction as F
from itertools import permutations
a=[F(i,10) for i in [7,9,11,13]]
eps=F(1,10**32)
beta=F(1,10**6)
N=10000
Q=1000*N
assert sum(a)==4
assert min(a)-3*eps*max(a)>(1+3*eps)/2
assert max(a)*(1+3*eps)<3*(1-3*eps)/2
assert 3*max(a)/min(a)<6
assert 800*F(6,N-6)<1
assert 4*F(6,N-6)<1
cs=[]
rel=[]
for x,y in permutations(a,2):
    s=(x+y)/2
    d=s*(1/x+1/y)/2-1
    b=-d/s
    assert d>=F(1,200) and b==1/s-(1/x+1/y)/2
    # diagonal second order coefficients on the original and transported mass
    c=d*y/(2*s)
    assert d+b*s*x/(2*s)==c and b*s*y/(2*s)==-c
    cs.append(c)
    rel.append(2*36*eps/((1-6*eps)*abs(b)))
assert 6*max(rel)<F(1,4)
tail=eps*Q**3/(1-eps*Q)
assert min(cs)>F(1,1000) and max(cs)<1
assert 3*beta+tail<min(cs)
off=eps*Q/(1-eps*Q)
assert 3*off<1 and 9*off<F(1,5)
print('edge range',min(cs),max(cs))
print('loop distance upper',6*max(rel))
print('diagonal tail',tail,'off diagonal series',off)
alpha=(F(3,10)+F(9,10)*off)/(1-3*off)
assert alpha<F(31,100)
assert 8*alpha**2<1
print('order radius',alpha)
