from fractions import Fraction as F
from itertools import product
from math import isqrt
mass={}
for m in range(5):
    rows={}
    for bits in product((0,1),repeat=4):
        h,j=sum(bits[:m]),sum(bits[m:])
        row=rows.setdefault(h+2*j,[])
        row.append(j)
    for row in rows.values():
        if len(set(row))<2:
            continue
        assert max(row)-min(row)==1
        r=F(row.count(max(row)),len(row))
        k=4*r*(1-r)
        mass[k]=mass.get(k,0)+F((1,4,6,4,1)[m]*2**m*len(row),81*16)
assert mass=={F(8,9):F(1,9),F(3,4):F(16,81)}
scale=10**14
def root(x):
    return F(isqrt(x.numerator*scale**2//x.denominator),scale)
v=1-sum(p*(1-root(1-k/1521)) for k,p in mass.items())
def lower_power(n):
    a=scale
    for _ in range(n):
        a=a*v.numerator//v.denominator
    return F(a,scale)
assert lower_power(20456)>F(19,100)
assert 1-lower_power(20456)<F(81,100)
print('Informative mass by coefficient',mass)
print('Squared overlap floor at 10228 pilots in trillionths',lower_power(20456)*10**12//1)
print('Necessary pilot count for two errors at most .05:',10229)
