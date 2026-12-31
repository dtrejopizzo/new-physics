from fractions import Fraction as F
from itertools import product
from math import prod,isqrt
def experiment(e,alt,d):
    tab={}
    for j in (1,2):
        for s,L in ((0,F(1,100)),(j,F(99,100))):
            for a,b in product(range(2),repeat=2):
                W=L*F(1 if a==b else 19,40)
                p=[e*(s==1)/2,e*(a+(s==2 and alt==b))/2,e*b/2]
                for bits in product(range(2),repeat=3):
                    row=tab.setdefault(bits[:d],[0,0])
                    row[j-1]+=W*prod(t if bit else 1-t for t,bit in zip(p,bits))
    assert all(sum(v[i] for v in tab.values())==1 for i in (0,1))
    return {k:((a+b)/2,(a-b)/2) for k,(a,b) in tab.items()}
from itertools import permutations
from math import factorial,comb
D=10**110
N=99600
p=1200
order=34
grid=[(i,j) for i in range(order+1) for j in range(order+1-i)]
corners=list(product((F(1,2),F(1)),(F(9,80),F(9,40))))
def root(x):
    return F(isqrt(x.numerator*D**2//x.denominator),D)
def blocks(e,y,g,b):
    L=F(99,100)
    a,c=root(1-y),root(y)
    t=experiment(e,0,3);u=experiment(e,1,3)
    keys=['000','100','010','001','110','101','011','111']
    A=[[[F(0)]*8 for _ in keys] for _ in range(4)]
    for i,key in enumerate(keys):
        k=tuple(map(int,key))
        for h,j in enumerate((0,3)):
            A[j][i][i]=(1-y)*t[k][h]+y*u[k][h]
    for i,j,f,h in [(2,3,e*g*b*(1-L/2-e*L/4),e*g*b*(L/2-e*L/4)),(4,5,e*e*L*g*b/4,e*e*L*g*b/4)]:
        for l,r in [(0,f),(3,h)]:
            A[l][i][j]=A[l][j][i]=r
    for i,j,r in [(1,2,e*g*L/8*(a+(1-e/2)*c)),(1,3,e*e*L*b*c/4),(4,6,e*e*L*b*c/4),(5,6,e*e*L*g*c/16)]:
        A[1][i][j]=A[1][j][i]=A[2][i][j]=r
        A[2][j][i]=-r
    return A
pairs=[(i,j) for block in [[0],[1,2,3],[4,5,6],[7]] for i in block for j in block]
def solve(A):
    r=A[0]
    m=[[(r[i][k] if l==j else F(0))+(r[l][j] if k==i else F(0)) for k,l in pairs]+[2*a[i][j] for a in A[1:]] for i,j in pairs]
    for i in range(20):
        assert m[i][i]>0
        m[i]=[v/m[i][i] for v in m[i]]
        for j in range(20):
            if i!=j and m[j][i]:
                m[j]=[v-m[j][i]*w for v,w in zip(m[j],m[i])]
    return [[row[k] for row in m] for k in range(20,23)]
def mm(a,b):
    return [[sum(x*y for x,y in zip(r,s)) for s in zip(*b)] for r in a]
def tr(a):return sum(a[i][i] for i in range(8))
def inv(a):
    v=[row[:]+[F(i==j) for j in range(8)] for i,row in enumerate(a)]
    for i in range(8):
        assert v[i][i]>0
        v[i]=[x/v[i][i] for x in v[i]]
        for j in range(8):
            if i!=j:v[j]=[x-v[j][i]*y for x,y in zip(v[j],v[i])]
    return [row[8:] for row in v]
m,B=1200,83
for e,y in [(F(9,10),F(157,200)),(F(1),F(33,40))]:
    M=blocks(e,y,*corners[0])
    r=M[0]
    H=solve(M)
    L=[[[F(0)]*8 for _ in range(8)] for j in H]
    for v,a in zip(L,H):
        for (i,j),x in zip(pairs,a):v[i][j]=x
    inv([[r[i][j]-F(i==j,10**8) for j in range(8)] for i in range(8)])
    ri=inv(r)
    a=sum(x*M[k+1][i][j] for k,row in enumerate(H) for x,(i,j) in zip(row,pairs))/3
    b=sum(tr(mm(mm(list(zip(*v)),ri),v)) for v in M[1:])/3
    C=[[x-y for x,y in zip(u,v)] for u,v in zip(mm(L[0],L[1]),mm(L[1],L[0]))]
    P=[1,4,5,7]
    assert all(r[i][j]==0 for i in P for j in range(8) if j not in P)
    p=sum(r[i][i] for i in P)
    g=sum(mm(r,C)[i][i] for i in P)-p*tr(mm(r,C))
    print('capture',e,'a b p g millionths',*[int(t*10**6) for t in (a,b,p,g)])
    tol=F(1,10**80)
    # Central real block inverse is exact. Include the root mesh in tangent bounds.
    assert max(abs(t) for mat in L for row in mat for t in row)<2
    assert 0<a-tol and b+tol<1 and abs(g)>tol and 0<p<1
    V=p*(1-p)
    kurt=(1-3*V)/V
    kurt=max(kurt,3)
    def loss(n):
        count=n//3
        c2=(abs(g)-tol)**2*count/V/(3+(kurt-3)/count)
        return c2/(8*n*(a+tol))
    d=loss(m)
    eps=(1-b-tol)/(1+(B-1)*(a+tol))
    first=F(3,2)*B*d/(N*(a+tol))**2
    jet=eps*first
    print('pair trace loss lower millionths, per batch and unrestricted',int(d*10**6),int(loss(N)*10**6))
    print('occupancy credit ppm lower',int(eps*10**6))
    print('identity response excess lower in quadrillionths: first and simultaneous',int(first*10**15),int(jet*10**15))
    assert jet>F(1,10**12)
