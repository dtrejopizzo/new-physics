from fractions import Fraction as F
from itertools import product
from math import comb,prod
W=list(product(range(2),repeat=4))
R=range(5)
a=F(2,5)
def P(x,y):
    return prod(a*(s+i) if j else 1-a*(s+i)
                for s,i,j in zip((1,1,0,0),x,y))
rows=[[sum(P(x,y) for x in W if sum(x)==r)/comb(4,r) for y in W] for r in R]
for row in rows:
    C=sum(v for v,y in zip(row,W) if sum(y)==2)
    print(C, (2*C+F(1,25))/3)
assert all(F(3,25)<=(2*sum(v for v,y in zip(row,W) if sum(y)==2)+F(1,25))/3<=F(199,625) for row in rows)
def char(u,v):
    return (-1)**sum(u[i]*v[i^1] for i in range(4))
for a in W:
    for b in W:
        assert sum(char(u,a)*char(u,b) for u in W)==16*(a==b)
assert F('.19')/900<F('.0146')**2
assert F('.19')*10000/(90000*99999)<F('.0005')**2
assert sum(F(75,2)**j/F(__import__('math').factorial(j)) for j in range(61))>10**15
risk=F(1,10**15)+(F(112,90000)+F('.0151')**2)/F('.9')**2
assert risk<F('.00182')
assert F('1.57')**900*50<F('1.6')**873
print('risk upper',risk)
