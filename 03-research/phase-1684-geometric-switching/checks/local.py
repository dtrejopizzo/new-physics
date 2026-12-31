from fractions import Fraction as F
from itertools import product
def moments(p,q):
    # Index t starts at one. Only ξ3,ξ4,ξ7,ξ8 and e2,e4,e6,e8 survive.
    a=b=c=F(0)
    for bits in product(range(2),repeat=8):
        x,y=bits[:4],bits[4:]
        weight=p**sum(x)*(1-p)**(4-sum(x))*q**sum(y)*(1-q)**(4-sum(y))
        l=(-1)**sum(x[:2]+y[:2])
        r=(-1)**sum(x[2:]+y[2:])
        a+=l*weight
        b+=r*weight
        c+=l*r*weight
    assert a==b==(1-2*p)**2*(1-2*q)**2 and c==a*b
    print(p,q,a,c)
for bits in product(range(2),repeat=10):
    s,b=bits[:2]
    out=[]
    for x,y in zip(bits[2:6],bits[6:]):
        b^=x
        s^=b^y
        out.append(s)
    assert sum(out)%2==sum(bits[j] for j in (4,5,7,9))%2
for p,q in [(F(0),F(0)),(F(1,7),F(1,10)),(F(1,2),F(0)),(F(0),F(1,2))]:
    moments(p,q)
