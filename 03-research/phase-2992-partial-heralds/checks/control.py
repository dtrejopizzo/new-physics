from fractions import Fraction as F
from itertools import product
M=[[F(1+i==j+1,12)+F(2,12) for j in range(3)] for i in range(3)]
def apply(A,v):
    return [sum(x*y for x,y in zip(row,v)) for row in A]
def law(A,v,c):
    p=[c*x for x in apply(A,v)]
    return p+[1-sum(p)]
q=[F(1,3)]*3
for i in range(3):
    s=[1+F(j==i,4) for j in range(3)]
    B=[[x*y for x,y in zip(row,s)] for row in M]
    for j in range(3):
        e=[int(k==j) for k in range(3)]
        assert law(M,e,F(1,2))==law(B,e,F(1,2)/s[j])
    u=[x/y for x,y in zip(q,s)]
    r=[x/sum(u) for x in u]
    assert law(M,q,F(1,2))==law(B,r,sum(u)/2)
    assert sum((x-y)**2 for x,y in zip(q[1:],r[1:]))>=F(1,882)
    for x,y in product(range(2),repeat=2):
        p=law(B,[1-x-y,x,y],1)
        assert min(p)>=0 and sum(p)==1
print('three isolated-corner choices, identical full laws, risk floor >= 1/3528')
