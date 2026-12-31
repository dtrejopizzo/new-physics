"""Unprojected two-derivative row Gram. First four bits are the donor."""
from fractions import Fraction as F
from itertools import combinations, product
def w(x):
    return F(1 if x==0 else 2 if x in (1,2,4,8) else 8 if x in (3,12) else 0,25)
def weight(x):
    return w(x&15)*w((x>>4)&15)*w(x>>8)
def act(x,i,create):
    if (x>>i)&1==create: return x,0
    return x^(1<<i),(-1)**bin(x% (1<<i)).count("1")
def row(pair,i,j):
    D={}
    # a_j a_i T - a_j T a_i + a_i T a_j - T a_i a_j
    for b,c in product((0,1,2,4,8,3,12),repeat=2):
        z=(b<<4)+(c<<8)
        for left,right,sign in [((j,i),(),1),((j,),(i,),-1),((i,),(j,),1),((),(j,i),-1)]:
            x,y=z+pair,z
            for k in left:
                y,t=act(y,k,1)
                sign*=t
            for k in right:
                x,t=act(x,k,0)
                sign*=t
            if sign: D[x,y]=D.get((x,y),0)+sign*w(pair)*w(b)*w(c)
    return D
def gram(a,b):
    return sum(v*b.get((x,y),0)/weight(x) for (x,y),v in a.items())/w(3)
alpha=F(43,25)
nu=F(71,25)**2
# The single-exterior rows have no reversed entries in the same row.
seen=set()
count=0
for pair in (3,12):
    opposite=[i for i in range(4) if not (pair>>i)&1]
    for i,j in combinations(opposite+list(range(4,12)),2):
        r=row(pair,i,j)
        if j<4:
            assert gram(r,r)==1
        elif i<4:
            for x,y in r:
                assert x!=y and (y,x) not in r
                assert (min(x,y),max(x,y)) not in seen
                seen.add((min(x,y),max(x,y)))
            assert sum(v*v/(weight(x)+weight(y)) for (x,y),v in r.items())==w(pair)*alpha
        else:
            assert gram(r,r)<=nu
        count+=1
print('local, projected single and raw double exterior rows',count)
def ratio(delta):
    h=4/delta-2
    return 1/(delta*(1+2*h/alpha+h*h/nu))
# Derivative of the denominator of ratio is negative through one.
assert 1-4/alpha+4/nu-16/nu<0
assert ratio(F(11,20))<F(172,1000)
assert F(172,1000)+F(68,1000)+F(1,2000)<F(1,4)
assert ratio(F(13,25))<F(166,1000)
t=F(13,100)
assert F(9,25)**2<=t
assert F(5,6)/(F(12,5)*(alpha+F(39,50)*t)+3*t)>F(17,100)
assert F(86,25)/(6*(F(86,25)+F(64,25)*(1-t)))<F(17,100)
for delta in (F(1,100),F(13,25),F(11,20),F(9,10)):
    # Two equally weighted orthogonal plus vectors with K eigenvalue delta/2.
    g=delta/(2-delta)
    assert g/2==1/(4/delta-2)
    costs=[F(1),alpha*g/2,alpha*g/2,nu*g*g/4]
    val=1/sum(1/z for z in costs)
    assert val==delta*ratio(delta)
    assert sum(z*(val/z)**2 for z in costs)==val
    print('saturating trace reduction',delta,val)
