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
owners={}
for pair in (3,12):
    for i,j in combinations(range(12),2):
        D=row(pair,i,j)
        n=sum(bool(pair&(1<<k)) for k in (i,j))
        if j<4: expected=1+4*n+8*(n==2)
        elif i<4: expected=(1+4*n)*F(71,25)
        elif i//4!=j//4: expected=F(71,25)**2
        else: expected=F(181,25) if i//2==j//2 else F(5)
        assert gram(D,D)==expected,(pair,i,j,gram(D,D),expected)
        for xy in D:
            if xy in owners:
                assert i==2 and j==3 and pair==12 and owners[xy]==(3,0,1) and xy[0]==xy[1] and not xy[0]%16
            owners[xy]=(pair,i,j)
assert gram(row(3,0,1),row(12,2,3))==8
print('132 wedge rows, only shared vacuum entries, normalized overlap 8')
alpha=F(43,25)
beta=F(71,25)
c=alpha/beta
for pair in (3,12):
    for i in range(4):
        if (pair>>i)&1:continue
        for j in range(4,12):
            r=row(pair,i,j)
            assert sum(v*v/(weight(x)+weight(y)) for (x,y),v in r.items())==w(pair)*alpha
assert max(F(181,25),5)<=beta**2
assert 17+8==5**2
def response(x,p):
    return x/(p+(5-p)*x)
def f(x):return x/(1-5*x)
def avg(a,p):return (response(a,p)+response(1-a,p))/2
def H(t):
    return t*t+F(2,5)*t*(1-t)+c*c*(1-t)**2/25
a=F(17,100)
m=avg(a,alpha)
r=1-5*m
k0=r*r/H(r)
hprime=2*r+F(2,5)*(1-2*r)-2*c*c*(1-r)/25
slope=(2*r*H(r)-r*r*hprime)/H(r)**2
intercept=k0-slope*r
assert slope>0 and intercept>0
for t in [F(0),F(1,4),F(1,2),F(1)]:
    assert (intercept+slope*t)*H(t)-t*t==(t-r)**2*(slope*(F(3,5)+c*c/25)*t+intercept*H(0)/r**2)
assert k0==1/(1+2*f(m)+c*c*f(m)**2)<F(554,1000)<F(5,9)
assert 1/(1+2*f(avg(F(1,6),alpha))+c*c*f(avg(F(1,6),alpha))**2)>F(5,9)
print('tangent at',m,'global upper',k0)
# Opposite two-site compressions with identical spectra, balanced + and - planes.
k=a/(1-a)
d,v,z=F(68,25)+k,F(113,75)+k,F(2,5)
floor=5-k*(v+4*d-4*z)/(d*v-z*z)
u=sum(x/(alpha*(1-x)+floor*x) for x in (a,1-a))/2
assert (1-floor*u)/(1-(floor-2)*u)>F(5,9)
assert 1/(1+2*f(m))>F(5,9)
assert 1/(1+2*f(m)+f(avg(a,beta))**2)<k0
for x,y in [(F(6,7),F(2,7)),(F(1),F(0)),(F(7,8),F(3,8))]:
    def g(q,p):return f(response(q,p)/2)
    def cost(q,p):return q/(5*q+2*p*(1-q))
    for p in (alpha,beta):
        assert all(g(q,p)==cost(q,p) for q in (x,y))
    value=1/(1+g(x,alpha)+g(y,alpha)+g(x,beta)*g(y,beta))
    if not y:assert value==F(5,6)
    if x==F(6,7):assert value*F(7,10)==F(177479456,319897505)
    print('paired',x,y,value)
