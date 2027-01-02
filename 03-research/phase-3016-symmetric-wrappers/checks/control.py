from fractions import Fraction as F
from math import isqrt
# Pauli classes modulo phase I,X,Y,Z use xor.
durations=[]
for p,seq in enumerate(((1,1),(1,),(2,),(1,2))):
    acc=0
    for x in seq:
        assert x in (1,2)
        acc ^= x
    assert acc==p
    durations.append(len(seq)*(F(2,len(seq)))**2)
assert sum(durations)/4==3
B=sum(4*(F(isqrt(min(t,500-t)*10**8)+1,10000)+2)**2
      for t in range(2,501))
n=499
dc,dr=F(1,10**13),F(2,10**12)
a=F(35,10**6)
base=F(1441,10**6)-(F(22,7)/502)**2+F(164060204,10**12)
noise=2*(5*(n*dc+B*dr)+511**2*(dc+dr)+n*5*4040*dc)
cost=4*n*7*a*a
for name,x in [('noise',noise),('coherent',cost),('total',base+noise+cost)]:
    print(name,'upper / 10^12',x*10**12//1+1)
assert base+noise+cost<F(1604,10**6)
