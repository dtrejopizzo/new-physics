"""Exact polynomial signs and information bounds for two resolved counts."""
from fractions import Fraction as Q
from math import comb
a=(-3,2,18,-24,9,-1)
def P(e):
    return sum(c*e**i for i,c in enumerate(a))
def info(e,r):
    k=e**2/6
    return k*k*(1/(1-e+k*(1-r))+2/(e/2-k*(1+r))+1/(k*(1-r)))
assert [sum(a[i]*comb(5-i,j-i) for i in range(j+1)) for j in range(6)]==[-3,-13,-4,12,8,1]
lo,hi=Q(4949,10000),Q(4950,10000)
assert P(lo)<0<P(hi)
assert Q(8408,10000)**4<Q(1,2)<Q(8409,10000)**4
e=Q(4,5)
assert info(e,0)<e**4<Q(1,2)
print("common crossing strictly between",lo,hi)
print("paired, passive, ratio",e**4,info(e,0),e**4/info(e,0))
print("passive trace bound on radius 3/25",info(e,Q(3,25)))
