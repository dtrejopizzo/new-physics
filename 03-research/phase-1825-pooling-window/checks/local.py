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
    sums=defaultdict(F)
    for (x,z),row in rows.items():
        for (i,j),t in row.items():
            if i//4==j//4 or not t: continue
            assert not any(rows.get((z,x),{}).values())
            assert sum(bool(s) for s in row.values())==1
            sums[i,j]+=W[x]**2*t*t/(W[x]+W.get(z,0))
    assert len(sums)==32
    assert set(sums.values())=={e**2/2*F(43,25)}
    print('ordered cross-copy entries',len(sums),'normalized cost',F(43,25))
test(2,F(4,5))
b=F(125,164)
assert 1-2/(7-F(82,25)*b)==F(5,9)
print('threshold',b,'maximal mixing ceiling',1-2/(7-F(82,25)))
