from fractions import Fraction as F
def wt(x):
    return bin(x).count("1")
def adj(A):
    return {(j,i):v for (i,j),v in A.items()}
def mul(A,B):
    out={}
    for (i,j),v in A.items():
        for (k,l),u in B.items():
            if j==k:
                out[i,l]=out.get((i,l),0)+v*u
    return {t:v for t,v in out.items() if v}
def sub(A,B):
    return {t:A.get(t,0)-B.get(t,0) for t in set(A)|set(B) if A.get(t,0)!=B.get(t,0)}
def sc(A,z):
    return {k:t*z for k,t in A.items() if t*z}
def add(A,B):
    return sub(A,sc(B,-1))
def comm(A,B):
    return sub(mul(A,B),mul(B,A))
def flip(i):
    return {(x-i,x):1 for x in range(8) if x&i}
def sign(i):
    return {(x,x):1-2*bool(x&i) for x in range(8)}
a,c,B=map(flip,(1,2,4))
def gen(P):
    return sub(mul(adj(B),P),mul(adj(P),B))
cost=F(2,3*4**6)
count=0
for j in range(1,13):
    v=F(1,2**j)
    D=2+v*v+2*v**4
    X,Y=2*v*v*(1+v*v)/D,v*(1-2*v*v)/D
    m=3*v*v/D
    assert (1+2*v*v)*X+2*v*Y==2*v*v
    assert 2*v*X+(2+v*v)*Y==v
    assert m<2*v*v/(1+2*v*v)
    if j<=6: cost+=m
    for x,y in [(X,Y),(1,0),(0,1),(0,0),(-1,2)]:
        P=add(sc(mul(a,sign(2)),x),sc(mul(sign(1),c),y))
        M=sub(comm(add(adj(a),sc(adj(c),v)),gen(P)),sc(mul(adj(c),gen(a)),2*v))
        u=v*(x-1)
        q=(x+v*y)**2+u*u+y*y+(u+y)**2
        assert sum(t*t for t in M.values())==4*q
        assert q>=m and ((x,y)!=(X,Y) or q==m)
        count+=1
assert F(1,2)-cost>F(1,16)
print(count,'pair norms, 12 minimizers and six-site bound passed')
