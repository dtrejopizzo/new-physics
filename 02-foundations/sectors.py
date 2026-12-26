"""Two disjoint triangular blocks. Exact outward integer interval arithmetic."""
from itertools import permutations
from pathlib import Path
from runpy import run_path

lib=run_path(str(Path(__file__).with_name('critical.py')))
Q,r,diff,act,price,check=[lib[s] for s in 'Q radius diff act price check'.split()]
T=10**30

def add(x,y):
    return x[0]+y[0],x[1]+y[1]
def neg(x):
    return -x[1],-x[0]
def mul(x,y):
    z=[a*b for a in x for b in y]
    return min(z)//T,-(-max(z)//T)
def div(x,y):
    check(y[0]>0)
    return min(a*T//b for a in x for b in y),max(-(-a*T//b) for a in x for b in y)
def integer(a):
    return a*T,a*T
def plus(x,y):
    return add(x[0],y[0]),add(x[1],y[1])
def minus(x,y):
    return plus(x,(neg(y[0]),neg(y[1])))
def prod(x,y):
    a,b=x
    c,d=y
    return add(mul(a,c),neg(mul(b,d))),add(mul(a,d),mul(b,c))
def divide(x,y):
    return div(x[0],y),div(x[1],y)
Z=integer(0)
zero=Z,Z
def total(seq):
    a=zero
    for x in seq:
        a=plus(a,x)
    return a

def reward(i,j,l,m,q):
    # critical.diff uses x, while the actual row amplitudes use conjugate x.
    a,b,h=diff(i,j,l,m,q)
    D=8*Q*Q
    def box(x):
        return (x-h)*T//D,-(-(x+h)*T//D)
    return box(a),box(-b)

axes=[(0,2),(1,3)]
def same(i,j,q):
    return all(price(i,k)==price(j,k) for k in q)
def gap(i,j,q):
    return add(reward(i,j,i,i,q)[0],reward(j,i,j,j,q)[0])

def weight(i,j):
    v=Z
    for q in axes:
        if same(i,j,q):
            continue
        a,b=reward(i,j,i,j,q)
        v=add(v,div(add(mul(a,a),mul(b,b)),gap(i,j,q)))
    return v

K={(i,j):weight(i,j) for i,j in permutations(range(10),2)}
def triangle(i,j,k):
    return tuple(9*K[i,j][a]+4*K[j,k][a]+K[k,i][a] for a in (0,1))
values={p:triangle(*p) for p in permutations(range(10),3)}
A=tuple(act.index(s) for s in (12,3,4))
B=tuple(act.index(s) for s in (15,0,7))
best=add(values[A],values[B])
second=max(values[p[:3]][1]+values[p[3:]][1] for p in permutations(range(10),6)
           if p not in (A+B,B+A))
check(best[0]-second>8*T//10000)
print("151200 assignments, only two leaders",best,"runner upper",second,"scale",T)

I=range(3)
H=[[(integer(a),integer(b)) for a,b in row] for row in
   [[(0,0),(3,0),(0,-1)],[(3,0),(0,0),(2,0)],[(0,1),(2,0),(0,0)]]]
def mat(f):
    return [[f(i,j) for j in I] for i in I]
def bracket(G,D,n):
    return mat(lambda i,j:divide(total(minus(prod(G[i][k],D[k][j]),prod(D[i][k],G[k][j]))
                                     for k in I),integer(n)))
def cubic(t):
    value=Z
    for q in axes:
        def entry(i,j):
            a,b=t[i],t[j]
            if same(a,b,q):
                return zero
            return divide(prod(H[i][j],reward(a,b,a,b,q)),gap(a,b,q))
        G=mat(entry)
        for i in I:
            # Subtract one common reward from all answers, constant in the rotation.
            R=mat(lambda l,m:reward(t[i],t[0],t[l],t[m],q))
            D=mat(lambda l,m:R[l][m] if l==m else zero)
            W=mat(lambda l,m:prod(H[l][m],R[l][m]))
            for n in (1,2,3):
                D=bracket(G,D,n)
                if n<3:
                    W=bracket(G,W,n)
            value=add(value,add(D[i][i][0],W[i][i][0]))
    return value
a,b=cubic(A),cubic(B)
print("oriented triples",a,b,"scale",T)
check(204*T//10**7<a[0]<=a[1]<206*T//10**7)
check(-206*T//10**7<b[0]<=b[1]<-204*T//10**7)
print("PASS opposite orientation advantage coefficient above 0.0000408")
