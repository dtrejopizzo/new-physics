from fractions import Fraction as Q
from itertools import product
e=Q(1,5)
best=0
for i,j in product(range(21),repeat=2):
    x,y=Q(i,20),Q(j,20)
    a,b,c=e-Q(2,5)*(x+y),e-(x+y)/10,(x-y)/5
    if min(a,b)>=0 and a*b>=c*c:
        best=max(best,(x+y)/10)
assert best==Q(1,20) and 4*best==e and Q(2,10)>=e
n=0
for i in range(21):
    e=Q(i,20)
    m=min(e,Q(1,2))
    for j,k in product(range(i+1),range(21)):
        t,l=Q(j,20),Q(k,20)
        plus,minus=t*l,(1-t)*(1-l)
        u=e*max(0,plus-minus)
        assert plus-u==e*min(plus,minus)+(1-e)*plus
        assert plus-u<=t*(1-t)<=m*(1-m)
        if t==m and l==1-m:
            assert plus-u==m*(1-m)
        n+=1
assert Q(20,27)-Q(5,7)==Q(5,189)
print('split',best,'merged',4*best,'modulus cases',n,'1936 scaled gap',Q(5,189))
