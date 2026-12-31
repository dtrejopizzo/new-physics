from fractions import Fraction as F
from itertools import product
from collections import defaultdict

def test(m,e):
    a=(1<<m)-1
    b=a<<m
    step=2*m
    d=2*step
    r=e/(1-e)
    w={}
    for x in range(1<<step):
        if x&a and x&b:
            continue
        j=bin(x).count('1')
        w[x]=e**j*(1-e)**(m-j)/(2 if j else 1)
    W={x+(y<<step):w[x]*w[y] for x,y in product(w,repeat=2)}
    assert sum(W.values())==1
    def act(x,i,create):
        if bool(x>>i&1)==create:
            return None,0
        return x^(1<<i),(-1)**bin(x% (1<<i)).count('1')
    def C(x,i):
        shift=i//step*step
        if x>>shift & (a|b) not in (a,b):
            return None,0
        y,s=act(x^((a|b)<<shift),i,False)
        return y,-s
    # Rows of the weighted Gram factor of C_i rho a_j* rho^-1 - a_j* C_i
    rows=defaultdict(lambda:defaultdict(F))
    for x in W:
        for i,j in product(range(d),repeat=2):
            y,s=act(x,j,True)
            if y in W:
                z,t=C(y,i)
                if t: rows[x,z][i,j]+=s*t*W[y]/W[x]
            y,s=C(x,i)
            if s:
                z,t=act(y,j,True)
                if t: rows[x,z][i,j]-=s*t
    gram=defaultdict(F)
    for (x,z),row in rows.items():
        for u,v in product(row,repeat=2):
            gram[u,v]+=W[x]*row[u]*row[v]
    for i,j,k,l in product(range(d),repeat=4):
        pred=0
        if i==j and k==l and i//m==k//m:
            pred=1
        elif (i,j)==(k,l) and i//m!=j//m:
            pred=1+r if i//step==j//step else 1+r/2-r**2*(1-e)**m/4
        assert gram[(i,j),(k,l)]==pred*e**m/2,(m,e,i,j,k,l,gram[(i,j),(k,l)]*2/e**m,pred)
    print(m,e,len(W),d**4,'entries OK')
for m in (2,3):
    for e in (F(1,2),F(4,5)):
        test(m,e)
