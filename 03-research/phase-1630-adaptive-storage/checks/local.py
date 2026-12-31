from fractions import Fraction as F
from itertools import product

# Three orthonormal rows of a four-port Walsh matrix compressed to
# two alternative orbitals and a common occupied spectator.
rows=((1,1,1,1),(1,-1,1,-1),(1,1,-1,-1),(1,-1,-1,1))
def det(a):
    if not a:
        return F(1)
    return sum((-1)**j*v*det([r[:j]+r[j+1:] for r in a[1:]]) for j,v in enumerate(a[0]))
def full(mask,p,q):
    return det([[F(rows[i][k],2) for k in (p,2)] for i in mask])*det([[F(rows[i][k],2) for k in (q,2)] for i in mask])
def compress(mask,p,q,x):
    # Matrix element of normally ordered inclusion, by minors.
    a=[[F(int(i==j)) for j in (q,2)] for i in (p,2)]
    b=[[F(rows[r][i],2)*(x if i!=2 else 1) for r in mask] for i in (p,2)]
    c=[[F(rows[r][j],2)*(x if j!=2 else 1) for j in (q,2)] for r in mask]
    return det([u+v for u,v in zip(a,b)]+[[-y for y in v]+[0]*len(mask) for v in c])
def entry(bits,p,q,x):
    yes=[i for i,b in enumerate(bits) if b]
    no=[i for i,b in enumerate(bits) if not b]
    return sum((-1)**sum(sub)*compress(yes+[i for i,b in zip(no,sub) if b],p,q,x) for sub in product(range(2),repeat=len(no)))
for bits in product(range(2),repeat=3):
    for p,q in product(range(2),repeat=2):
        f=lambda x:entry(bits,p,q,x)
        truth=sum(full(m,p,q) for m in ([0,1],[0,2],[0,3],[1,2],[1,3],[2,3]) if tuple(int(i in m) for i in range(3))==bits)
        assert f(1)==truth and f(0)==(entry(bits,0,0,0) if p==q else 0)
        assert f(F(1,2))==(3*f(0)+truth)/4
print("32 compressed branch entries and quadratic interpolation OK")
for D in (16,20,116):
    W=sum(D**j for j in range(D+1))
    C=1000*(D+1)*3**D
    B=32*C*C*(2*W)**2
    print(D,"growth coefficient bits",B.bit_length())
