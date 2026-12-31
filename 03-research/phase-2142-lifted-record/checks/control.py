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
    v=[row[:]+[F(i==j) for j in range(len(a))] for i,row in enumerate(a)]
    for i in range(len(a)):
        assert v[i][i]>0
        v[i]=[x/v[i][i] for x in v[i]]
        for j in range(len(a)):
            if i!=j:v[j]=[x-v[j][i]*y for x,y in zip(v[j],v[i])]
    return [row[len(a):] for row in v]
m,B=1200,83
for e,y in [(F(9,10),F(157,200)),(F(1),F(33,40))]:
    for g,b in (corners[0],corners[-1]):
        r,x,y0,z=blocks(e,y,g,b)
        zero=[[F(0)]*8 for _ in range(8)]
        def component(M,first):
            return [[v/(g if first else b) if (({i,j} in ({1,2},{5,6}))==first) else F(0)
                     for j,v in enumerate(row)] for i,row in enumerate(M)]
        mats=[[r,zero,zero,z]]+[[r,component(x,k),component(y0,k),zero] for k in (True,False)]
        def gram(U,V):
            return sum(v*V[k+1][i][j] for k,row in enumerate(solve(U)) for v,(i,j) in zip(row,pairs))/3
        G=[[gram(U,V) for V in mats] for U in mats]
        assert G[0][1]==G[0][2]==0 and G[1][2]==G[2][1]
        inv([[G[i][j]-F(i==j,1000) for j in range(3)] for i in range(3)])
        print('capture',e,'z',g*b,'Gram diagonal millionths',*[int(G[i][i]*10**6) for i in range(3)],'cross',int(G[1][2]*10**6))
