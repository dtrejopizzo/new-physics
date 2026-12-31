from fractions import Fraction as Q
assert (1+Q(3,128))**16<2
# Orthogonal u symbols have squared length 1/2, v has squared length eta.
# Private fillers never enter distinct-vertex inner products.
m=4
eta=Q(1,4)
def sign(s,i):
    return (-1)**(bin(s%2**i).count("1"))
def row(s):
    k=bin(s).count("1")
    a={s:Q(1)} if k<m else {}
    if k<=m:
        for i in range(8):
            if s>>i&1:
                a[s^2**i]=2*eta*sign(s,i)
    if k>=m:
        a[-1]=1
    return a
def dot(a,b):
    return sum((eta if j==-1 else Q(1,2))*v*b.get(j,0) for j,v in a.items())
edges=0
for s in range(256):
    a=row(s)
    assert dot(a,a)<=1
    for i in range(8):
        if not s>>i&1:
            assert dot(a,row(s+2**i))==eta*(sign(s,i) if bin(s).count("1")<m else 1)
            edges+=1
print("small cube edges", edges)
n=2048
assert n==16*128 and Q(n,4*128)==4
assert Q(4,2**128)<Q(1,10**37)
print("n=2048: deficit < 10^(-37), calibrated support >= 2")
