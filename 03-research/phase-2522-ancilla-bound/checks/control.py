from fractions import Fraction as F
from itertools import combinations
w,a,x=F(1,6),F(99,100),F(99,101)
z=a*a
y=2*x*x-1
m=[1,(x+y)/2,(y+2*y*y-1)/2]
pairs=list(combinations(range(7),2))
H={}
def score(k,q):
    g=[0]*(2+k)+[1]*(4-k)
    R=[[F(0)]*7 for _ in range(7)]
    R[0][0]=w*w
    D=[]
    for i in range(1,7):
        R[i][i]=w**3
    for i,j in pairs:
        d=k-2*g[j-1]
        R[i][j]=R[j][i]=w**3*z*a*m[abs(d)] if not i else w**4*z*m[2*abs(g[i-1]-g[j-1])]
        D.append(R[i][j]*(k+q-(d if abs(d)==1 else 0)) if not i else F(0))
    M=[[R[i][u]*(j==v)-R[i][v]*(j==u)+(i==u)*R[v][j]-(i==v)*R[u][j] for u,v in pairs]+[2*t] for (i,j),t in zip(pairs,D)]
    orig=[row[:] for row in M]
    for i in range(len(M)):
        p=M[i][i]
        assert p>0
        M[i]=[v/p for v in M[i]]
        for j in range(len(M)):
            if i!=j:
                M[j]=[v-M[j][i]*u for v,u in zip(M[j],M[i])]
    K=[row[-1] for row in M]
    assert all(sum(t*v for t,v in zip(row,K))==row[-1] for row in orig)
    if q==-1: H[k]=8*sum(t*t for t in D)/w**3
    return 2*sum(t*v for t,v in zip(D,K))
f={(k,q):score(k,q) for k in range(3) for q in (-2,-1,0)}
assert all(v==f[2-k,-2-q] for (k,q),v in f.items())
c=lambda q:sum(n*f[k,q] for k,n in enumerate([24,64,24]))
assert 0<c(-1)<c(0)
print("C =",c(-1))
print("floor(10^6 C) =",int(10**6*c(-1)))

from itertools import product
seen=set()
for rails in combinations(range(8),2):
    for species in product(range(2),repeat=2):
        X=frozenset((i,"C",j,v) for i,j in zip(rails,species) for v in range(4))
        for r in set(range(8))-set(rails):
            for v in range(4):
                for row in X:
                    u=(X-{row})|{(r,"A",0,v)}
                    assert u not in seen
                    seen.add(u)
assert len(seen)==112*6*32
upper=sum(n*f[k,-1]*H[k]/(f[k,-1]+H[k]) for k,n in enumerate([24,64,24]))
ceil=lambda x:-((-x.numerator)//x.denominator)
print("Distinct noise strings",len(seen))
print("Passive coefficient upper rounded up / 10^6",ceil(10**6*upper))
print("Relative deficit lower rounded down / 10^6",int(10**6*(1-upper/c(-1))))
