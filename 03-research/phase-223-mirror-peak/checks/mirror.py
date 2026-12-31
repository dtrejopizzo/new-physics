from fractions import Fraction as F
from math import factorial

s=F(222,100)
A=F(1,2)/(s*s/4-1)
c=F(1,2)-1/s
assert 2*s*s<F(314,100)**2
for eta,w,T,G,target in [
    (1,1528,1433,55000,453),
    (99,1440,1556,160000,453),
    (1,723,3705,48000000000000,488),
    (99,549,5080,20000000000000000000,488)]:
    eta=F(99,100) if eta==99 else F(1)
    w,T=F(w,10000),F(T,100)
    lam=F(1,2)/(1+(s*w)**2)
    z=w*T
    assert 0<z<3
    co=sum((-1)**j*z**(2*j)/factorial(2*j) for j in range(21))
    si=sum((-1)**j*z**(2*j+1)/factorial(2*j+1) for j in range(21))
    err=F(3**42,factorial(42))
    h=co+si/(s*w)
    hp=-w*si+co/s
    low=h-err*(1+1/(s*w))
    assert low>0 and lam/s>A*c
    assert lam*(hp-err*(w+1/s))+(lam/s-A*c)*low>0
    exp_low=sum(T**j/factorial(j) for j in range(161))
    bound=lam*eta+G/exp_low/(1-1/exp_low**2)*(lam+A)*c/(1-c)
    assert bound<F(target,1000)
    print(eta,G,'upper millionths rounded up',int(bound*10**6)+1)
b=F(453,1000)
assert 8*b**4 < (F(3,4)-4*b**4)**2
print('no gain at 453/1000')
