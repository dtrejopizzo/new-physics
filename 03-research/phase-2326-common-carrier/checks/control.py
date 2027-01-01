from fractions import Fraction as F
from itertools import product
def roots(t):
    return ((1-t*t)/(1+t*t),2*t/(1+t*t))
def dot(p,q):
    return sum(a*b for a,b in zip(p,q))
vals=[roots(F(i,4)) for i in range(5)]
for p,q,r,s in product(vals,repeat=4):
    a,b=dot(p,q),dot(r,s)
    assert dot([x*y for x in p for y in r],[x*y for x in q for y in s])==a*b
    assert 1-a*b<=2-a-b
print("product comparisons",5**4)
for a,b,c,d in product(range(-2,3),repeat=4):
    plus=(a-d)**2+(b+c)**2
    minus=(a+d)**2+(b-c)**2
    assert plus+minus==2*(a*a+b*b+c*c+d*d)
    assert plus-minus==-4*(a*d-b*c)
print("reflection checks",5**4)
