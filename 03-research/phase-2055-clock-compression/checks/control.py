from fractions import Fraction as F
from itertools import product,combinations
from math import prod
# Bright spatial direction q and orthogonal unit tangent r, both rational.
q=[F(1,2)]*4
r=[F(1,2),F(1,2),F(-1,2),F(-1,2)]
b=F(54,1000)
t=F(1,5)
d=F(1,100)
u=F(1,50) # bright-dark covariance derivative
def dot(x,y):return sum(a*c for a,c in zip(x,y))
assert dot(q,q)==dot(r,r)==1 and dot(q,r)==0
def record(x,y,loss):
    out=[]
    for s in product(range(2),repeat=len(x)):
        base=prod(b if a else 1-b for a in s)
        z=[(a-b)/(b*(1-b)) for a in s]
        out.append((base*(1+loss*t*dot(z,[a*a for a in x])),
                    base*loss*dot(z,[d*a*a+2*u*a*c for a,c in zip(x,y)])))
    assert sum(a for a,c in out)==1 and sum(c for a,c in out)==0
    assert all(a>0 for a,c in out)
    return out
def info(cells):return sum(y*y/x for x,y in cells)
p=b+t
quantum=d*d/(p*(1-p))+4*u*u/(p+b-2*p*b)
four=record(q,r,1)
assert info(four)<quantum
print('raw Fisher',info(four),'quantum Fisher',quantum)
# Diagonalize a pure cross tangent after switching off the bright derivative.
d=F(0)
assert info(record([F(1),F(0)],[F(0),F(1)],1))==0
# Equal mixing gives t/2 per port and derivatives +/-u.
balanced=[(b*(1-b)+t/2-b*t,u),(b*(1-b)+t/2-b*t,-u)]
assert info(balanced)==4*u*u/(p+b-2*p*b)
print('rotated Fisher',info(balanced))
d=F(1,100)
laws=[]
for S in combinations(range(4),2):
    laws.append(record([a if i in S else 0 for i,a in enumerate(q)],
                       [a if i in S else 0 for i,a in enumerate(r)],1))
half=record(q,r,F(1,2))
for i in range(16):
    assert all(sum(z[i][j] for z in laws)/6==half[i][j] for j in range(2))
assert info(half)<=sum(map(info,laws))/6
print('six-pair simulation, 16 masses and derivatives exact')
price=F(987,100)/F(4,5)**2*(1+9*F(1,625))/(1+F(1,625))
for n,stored in [(71782,F(88795,10**7)),(100000-2*F(95,100)*14050/F(996,1000),F(8768875,10**9))]:
    direct=1/(n*F(1338196,10**9)+price)
    assert direct>stored
    print('direct lower billionths',direct*10**9//1,'relative reduction lower ppm',(1-stored/direct)*10**6//1)
