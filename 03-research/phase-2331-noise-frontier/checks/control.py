from fractions import Fraction as F
from itertools import product
for n in range(1,15):
    w=[F(1+i%3,2**i) for i in range(n)]
    for j in range(n):
        x=[int(i==j) for i in range(n)]
        assert w[j]==sum(w)*x[0]+sum(sum(w[i:])*(x[i]-x[i-1]) for i in range(1,n))
print("boundary basis",105)
count=0
for a in range(65):
    for b in range(a+1):
        r=F(3*a+b,2)
        assert F(3*(a+b),2)<=3*r/2
        assert 3*a+F(3*b,2)<=9*r/4
        assert 3*(a+b)<=3*r
        assert 3*a+2*b<=5*r/2
        count+=1
print("scale pairs",count)
count=0
for i,j in product(range(101),range(1,51)):
    s,t=F(i,100),F(j,100)
    rates=[(F(5,2),F(1,2)),(4,F(1,2)+s),(2,F(2,5)),(F(5,2),F(2,5)+s/2),(F(11,4),F(2,5)+s)]
    assert min(min(c/d,c*t) for d,c in rates)==min(2*t/5,F(1,8)+s/4)
    count+=1
print("exponent pairs",count)
