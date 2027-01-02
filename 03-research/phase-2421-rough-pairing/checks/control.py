from fractions import Fraction as F
from itertools import product
for d in (4,6,8,10):
    k=2
    vals=[]
    for e in product((-1,1),repeat=d):
        a=F(sum((e[i]+e[i+1])**2 for i in (0,2)),2*d)
        vals.append(a)
        X=2*d*(a*a-2*a/d+F(k,d*d))+F(2*d,d-k)*(a-F(k,d))**2
        assert 0<=X<=12*d*(a*a+F(k*k,d*d))
    for j,c in [(1,1),(2,3),(4,105)]:
        assert sum(a**j for a in vals)<=len(vals)*c*F(k,d)**j
    print(d,len(vals),"passed")
