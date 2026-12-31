from fractions import Fraction as F
n=2*(3049996+533334)
for d,s in [(F(12,10**15),0),(0,F(11,10**8)),(F(6,10**15),F(77,10**9))]:
    cost=n*(d+s*s)
    print(n, 'extra ppb', cost*10**9)
    assert F(2911,10**9)+cost<F(3,10**6)
x=n*F(11,10**8)
assert 0<x<1 and (x-x**3/6)**2>F(45,100)
