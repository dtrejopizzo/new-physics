"""Exact checks of the transfer and audit constants and controlled exchange."""
from fractions import Fraction as F
from math import factorial
from itertools import product
def exp_lower(x,n):
    return sum(x**i/F(factorial(i)) for i in range(n+1))
assert exp_lower(F(1,3),4)>F(71,51)
assert exp_lower(F(7,10),4)>2
assert exp_lower(1,5)+F(7,6*720)<F(11,4)
assert exp_lower(4,10)>50
n=100000
c=F(15,10000)
bad,good,err=F(2,1000),F(25,100000),F(5,10000)
cut=F(199,1000)
upper=F(4,5)*(F(1,5)+c+F(71,5)*(bad+err))
lower=F(4,5)*(F(3,10)*F(92,100)-c-F(71,5)*(good+err))
assert min(cut-upper,lower-cut)>F(9,1000)
assert n*bad/10-14*F(7,10)>4
assert 15-n*good*F(7,4)/5>4
assert n*F(9,1000)**2/2>4
print('Null',upper,'alternative',lower)
def angle(bits,t):
    if len(bits)==1:
        return bits[0]*t
    return angle(bits[:-1],t/2)-(-1)**bits[-1]*angle(bits[:-1],t/2)
for m in range(1,9):
    hits=0
    for bits in product(range(2),repeat=m):
        a=angle(bits,F(1))
        assert a==int(all(bits))
        hits+=2*a
    assert hits==2
print('Exact controlled angles through eight controls, two failing strings per width')
