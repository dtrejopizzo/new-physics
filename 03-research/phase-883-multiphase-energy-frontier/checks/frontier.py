from fractions import Fraction as F
from itertools import combinations
def dot(a,b): return sum(x*y for x,y in zip(a,b))
for D in range(2,11):
    t=F(1,5)
    e=[F(2*i-D+1,2) for i in range(D)]
    r=[[((1-t)*(i==j)+t)/D for j in range(D)] for i in range(D)]
    v=dot(e,e)/D*t*t/((1-t)*(t+F(2,D)))
    def bil(k,l):
        return sum(dot(a,[dot(row,b) for row in r]) for a,b in zip(k,l))-D*sum(dot(a,row)*dot(b,row) for a,b,row in zip(k,l,r))
    def func(k):
        return sum((e[j]-e[i])*r[i][j]*k[i][j] for i,j in combinations(range(D),2))
    opt=[[(a-b)/D for b in e] for a in e]
    assert func(opt)**2==v*bil(opt,opt)
    for i,j in combinations(range(D),2):
        k=[[F(0)]*D for _ in range(D)]
        k[i][j],k[j][i]=1,-1
        assert func(k)*func(opt)==v*bil(k,opt)
    if D==4: assert v==F(5,56)
    print('rails',D,'cost',v)
