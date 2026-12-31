from fractions import Fraction as F
from itertools import product
chars=((1,1,1,1),(1,1,-1,-1),(1,-1,1,-1),(1,-1,-1,1))
for a,b in product(range(4),repeat=2):
    assert sum(x*y for x,y in zip(chars[a],chars[b]))==4*(a==b)
for a,b,k in product((-1,1),(-1,1),range(-100,101)):
    w=F(a+b+2*a*b,4)
    assert abs(w)==F(2+a+b,4)
    assert abs(w*F(k,100))<=abs(w)
for j in range(101):
    m=F(j,100)
    p=max(m,F(1,2))
    assert p*min(1,2*m)==m
    assert 2*p-1==max(0,2*m-1)
assert 2*(F(97,100)-F(8,1000)-F(4,100))-1==F(844,1000)
assert 20000*F(4,100)**2/2==16
print('Pauli characters, 804 spectral bounds, 101 sharp mixtures and audit margins passed')
