from fractions import Fraction as F
from itertools import product
count=0
for s in range(1,6):
    v=(s,0,0,1)
    u=(1,0,0,s)
    def ell(x):
        return F(sum(i*j for i,j in zip(x,u)),2*s)
    def D(x):
        a,b,c,d=x
        return (-s*c,a-s*d,0,c)
    def G(x):
        a,b,c,d=x
        return (-s*b,0,a-s*d,b)
    assert not any(D(v)+G(v)) and ell(v)==1
    units=[tuple(int(i==j) for j in range(4)) for i in range(4)]
    for x,y in product(units,repeat=2):
        for op in D,G:
            for k in range(4):
                left=ell(tuple(2*i*y[k]+j*op(y)[k] for i,j in zip(op(x),x)))
                assert left==ell(x)*op(y)[k]
                count+=1
p=F(1,5)
assert 1/(p*(1-p))==F(25,4)<2/p<16
assert 5*8<=128 and 12*4<=128
assert 4096**2>4096*4095
print(count,'two-site components passed; reciprocal costs and signal tests passed')
