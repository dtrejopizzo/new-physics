from fractions import Fraction as F
from itertools import product
def mat(x):
    return [[F(1) if i==j else x for j in range(3)] for i in range(3)]
def mul(a,b):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
values=[]
for x in (F(2,5),-F(2,5)):
    G=mat(x)
    H=mul(G,G)
    l,m=1+2*x,1-x
    assert min(l,m)>0
    assert all(H[i][j]==(l+m)*G[i][j]-l*m*(i==j) for i,j in product(range(3),repeat=2))
    assert 4*(1-x*x)==F(84,25)
    values.append(max(l,m)/3)
    print('correlation',x,'squared commutator',4*(1-x*x),'retention',values[-1])
assert values==[F(3,5),F(7,15)]
print('retention gap',values[0]-values[1])
assert (1+abs(F(2,5)))/2==F(7,10)
for n in [4,16,64]:
    print('grid',n,'maximum squared rounding penalty',F(1,2*n*n))
