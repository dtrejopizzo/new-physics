from fractions import Fraction as F
from itertools import combinations
w,a,x=F(1,6),F(99,100),F(99,101)
z=a*a
y=2*x*x-1
m=[1,(x+y)/2,(y+2*y*y-1)/2]
pairs=list(combinations(range(7),2))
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
        D.append(R[i][j]*(1 if q==0 else -d) if not i else F(0))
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

    A=[[F(0)]*7 for _ in range(7)]
    for (i,j),v in zip(pairs,K):
        A[i][j]=v
        A[j][i]=-v
    return A
A,B=score(1,-1),score(1,0)
sq=sum(sum(A[i][l]*B[l][j]-B[i][l]*A[l][j] for l in range(7))**2 for i in range(7) for j in range(7))
assert sq>0
print("floor(10^6 times squared commutator norm)",int(sq*10**6))
for n in range(7):
    for x in range(2**n):
        for y in range(2**n):
            assert sum((-1)**bin(s&(x^y)).count("1") for s in range(2**n))==2**n*(x==y)
print("Masks through six spectators OK")
