from fractions import Fraction as F
from math import comb
tests=0
for r in range(2,9):
    for k in range(1,r+1):
        m,M=sorted([comb(r,k),comb(r,k-1)])
        for y in (F(1),F(2,3),F(3,5),F(1,2)):
            if y*M<=m:
                continue
            a,b=y.numerator,y.denominator
            for j in range(20):
                L=M*(j+1)
                counts=[(L*a+i)//b for i in range(b)]
                assert sum(counts)==L*a
                assert min(counts)>=m*(j+1)
                assert (max(counts)+m-1)//m <= (L*a+m*b-1)//(m*b)
                tests+=1
assert 4**12<2**5*3**12
assert F(2,5)-F(1,3)==F(1,15)
assert 2*1000**2==20*100000
print(tests,'prefix checks; intermediate bounds 1/15 to below 1/6 bit; tail exponent 20')
