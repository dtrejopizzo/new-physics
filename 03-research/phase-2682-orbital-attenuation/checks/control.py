from fractions import Fraction as F
from itertools import product,combinations
from math import prod
count=0
for a in product([F(i,5) for i in range(6)],repeat=4):
    D=prod(a)
    for I in combinations(range(4),2):
        J=set(range(4))-set(I)
        assert not J.intersection(I)
        assert prod(a[i] for i in I)*prod(a[j] for j in J)==D
    assert min(a)**4<=D
    count+=1
delta=F(1,25000)
k=(1-delta)**2
assert (1-4*delta)/3>F(1,20)
assert 1/(2*k*k)<F(5001,10000)
d=F(9,10)
g=d*k*F(98,100)*F(99995,100000)
assert F(4,9100)+F(2,100)**2<=F(29,1000)**2
U=(F(4,90900)+F(1,100)*F(39,1000)**2)/g**2
f=lambda x:(1/(1-x)+1/(2+x))/3
L=4/(2400+100000*d*(f(F(0))+f(F(1,10)))/2)
print(count,'filters; U/L',U/L)
assert U/L<F(94,100)
