"""Exact two-site audit of the projected commutator cost, real swap basis."""
from fractions import Fraction as F
from itertools import product
def bit(x,i): return (x>>i)&1
def weight(x):
    w=F(1)
    for s in (0,3):
        w*=F(2 if bit(x,s) else 3,5)
        w*=F((1,2,2,0)[(x>>(s+1))&3],5)
    return w
W=list(map(weight,range(64)))
assert sum(W)==1
def move(x,i,create):
    if bit(x,i)==create: return x,F(0)
    return x^(1<<i),F((-1)**(bin(x% (1<<i)).count("1")))
def C(x,i):
    s=i-i%3
    if i!=s:
        y,t=move(x,2*s+3-i,0)
        return y,t*(1 if bit(x,s) else -F(2,3))
    y,t=move(x,s,0)
    if bit(y,s+1)==bit(y,s+2): return x,F(0)
    return y^(6<<s),t*F(5,3)
def gram(A,B):
    return sum(W[x]*v*B.get((x,y),0) for (x,y),v in A.items())
def G(i,j):
    a={}
    g=F(4,15) if i%3 else F(8,9)
    for x,w in enumerate(W):
        if not w: continue
        z,t=move(x,j,1)
        y,u=C(z,i)
        a[x,y]=t*u*W[z]/w/g
        z,t=C(x,i)
        y,u=move(z,j,1)
        a[x,y]=a.get((x,y),0)-t*u/g
    return {(x,y):(W[x]*a.get((x,y),0)+W[y]*a.get((y,x),0))/(W[x]+W[y])
            for x,y in set(a)|{(y,x) for x,y in a} if W[x]}
D={ij:G(*ij) for ij in product(range(6),repeat=2)}
cost={(False,False):F(15,16),(True,False):F(75,16),
      (False,True):F(153,160),(True,True):F(39,8)}
for (i,j),A in D.items():
    if i//3!=j//3:
        assert gram(A,A)==cost[bool(i%3),bool(j%3)]
        for kl,B in D.items():
            if kl!=(i,j): assert not gram(A,B)
    elif i%3 and not j%3: assert not gram(A,A)
    elif not i%3 and j%3: assert gram(A,A)<=F(27,16)
    else:
        for x,y in A:
            assert sum(D[k,k].get((x,y),0) for k in range(6))==F(45,8)*sum(
                D[k,k].get((x,y),0)*F(8,15) for k in (0,3))
print('two-site real swap projected costs verified')
for key,v in cost.items(): print(key,v)
