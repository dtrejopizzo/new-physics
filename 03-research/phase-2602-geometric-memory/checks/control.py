from fractions import Fraction as F
from itertools import product
L,G=3,5
s=F(6,5)
for d in (F(0),F(1,4),F(1,2),F(1)):
    def moment(reset):
        a,b=F(L-1,L),s/L
        for _ in range(G-1):
            a,b=(1-reset)*a+reset*(a+b)*(L-1)/L,s*((1-reset)*b+reset*(a+b)/L)
        return a+b
    total=0
    for bits in product(range(2),repeat=G-1):
        lengths=[1]
        for bit in bits:
            if bit: lengths.append(1)
            else: lengths[-1]+=1
        w=d**sum(bits)*(1-d)**(G-1-sum(bits))
        for n in lengths: w*=1+(s**n-1)/L
        total+=w
    raw=moment(1-(1-d)**2)
    assert raw<=total==moment(d)<=1+(s**G-1)/L
    assert (raw<total)==(0<d<1)
    print(d,raw,total)
