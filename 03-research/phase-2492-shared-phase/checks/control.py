from itertools import product
from fractions import Fraction as F
count=0
for q in range(2,9):
    r=2*q-1
    for n,a,b in product(range(-r,r+1),repeat=3):
        if abs(n)+abs(a)+abs(b)>r or q*n+(q-1)*(a+b):
            continue
        count+=1
        if n:
            assert abs(n)==q-1 and abs(a+b)==q and a*b>=0
            assert q*abs(n)+(q+1)*(abs(a)+abs(b))==2*q*q
        elif a or b:
            assert a==-b and (q+1)*(abs(a)+abs(b))>=2*q+2
for d,q,n,m in product(range(2,9),range(2,9),range(1,9),range(1,9)):
    h2=F(d,q*q)
    eff=n-F(n*n)*h2/((n+m)*h2)
    assert 1/eff==F(1,n)+F(1,m)
print(count,'balanced triples and 3136 scalar Schur complements passed')
