from fractions import Fraction as F
from itertools import product
from math import factorial
X=[[0,1],[1,0]]
Y=[[0,-1j],[1j,0]]
Z=[[1,0],[0,-1]]
for a,b,c,d in product(range(2),repeat=4):
    I=int(a==c and b==d)
    swap=int(a==d and b==c)
    assert 3*I-sum(P[a][c]*P[b][d] for P in (X,Y,Z))==4*I-2*swap
N=100000
def exp_lower(x):
    return sum(x**k/factorial(k) for k in range(22))
for eta,known in [(F(13,200),True),(F(21,100),False)]:
    q=eta**2
    t=q/10
    u=F(9,10)-2*t
    w=3*t*t/u
    B=17*q/800 if known else 3*q*(t-t*t/2)/4-w/(1-w)
    assert exp_lower(N*B)>2000 and exp_lower(N*q/32)>2000
    print('calibrated',known,'efficiency',eta,'log lower',N*B,'tail exponent',N*q/32)
assert F(57,800)-F(3,67)>F(1,40)
for i in range(1,101):
    t=F(i,1000)
    u=F(9,10)-2*t
    w=3*t*t/u
    assert t<=u/3 and w*u/3==t*t
    for x,y in product(range(4),repeat=2):
        D=x==3 or y==3
        V=x==y==0
        for z in ((1,-2) if x in (1,2) and y in (1,2) else (0,)):
            assert 1+t*z-F(9,10)*D-w*V>=F(1,10)
            assert 1+F(z-8*D,10)>=F(1,5)
print('16 spin entries, 100 factor grids and all binary reports pass')
bits=list(product(range(2),repeat=4))
from math import prod
for p in (F(0),F(1,10),F(1,2)):
    for latent in bits:
        for subset in bits:
            expectation=0
            for noise in bits:
                y=[(max(x,z)-p)/(1-p) for x,z in zip(latent,noise)]
                expectation+=p**sum(noise)*(1-p)**(4-sum(noise))*prod(v for v,s in zip(y,subset) if s)
            assert expectation==prod(x for x,s in zip(latent,subset) if s)
assert 16**2*18**2*6**4<10**9
print('768 corrected four-bit monomial expectations and loose variance constant pass')
