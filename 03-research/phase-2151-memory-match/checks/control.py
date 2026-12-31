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
    t=experiment(e,0,2)
    J=sum(b*b/a for a,b in t.values())
    P=16*(e*F(99,1600))**2/(t[0,1][0]+t[1,0][0])
    lower=(2+root((J-P/2)/J))**2/(J+P/2)
    print(e,'J P lower millionths',*[int(v*10**6) for v in (J,P,lower)])
    r,x,y0,z=blocks(e,y,*corners[0])
    zero=[[F(0)]*8 for _ in range(8)]
    def component(M,first):
        return [[v if (({i,j} in ({1,2},{5,6}))==first) else F(0)
                 for j,v in enumerate(row)] for i,row in enumerate(M)]
    mats=[[r,zero,zero,z]]+[[r,component(x,k),component(y0,k),zero] for k in (True,False)]
    scores=[]
    for A in mats:
        H=solve(A)
        row=[]
        for a in H:
            L=[[F(0)]*8 for _ in range(8)]
            for (i,j),v in zip(pairs,a):L[i][j]=v
            assert max(abs(v) for line in L for v in line)<2
            row.append(L)
        scores.append(row)
    def dot(A,B):return sum(tr(mm(a,list(zip(*b)))) for a,b in zip(A,B))/3
    def tangent(g,b):
        rho,_,_,Z=blocks(e,y,g,b)
        M=[[zero,zero,Z]]+[m[1:] for m in mats[1:]]
        return [[dot(M[i],scores[j])+dot(M[j],scores[i])-dot([mm(rho,a) for a in scores[i]],scores[j])
            for j in range(3)] for i in range(3)]
    G=tangent(*corners[0])
    E=tangent(*corners[-1])
    from math import comb
    # polynomial arithmetic on unit square
    def add(*args):
        out={}
        for A in args:
            for k,v in A.items():out[k]=out.get(k,0)+v
        return out
    def mul(A,B):
        out={}
        for (i,j),a in A.items():
            for (k,l),b in B.items():out[i+k,j+l]=out.get((i+k,j+l),0)+a*b
        return out
    def scale(A,s):return {k:s*v for k,v in A.items()}
    one={(0,0):F(1)}
    u=add(one,{(1,0):F(1)})
    v=add(one,{(0,1):F(1)})
    def entry(i,j):
        return add(scale(one,G[i][j]),scale(add(mul(u,v),scale(one,-1)),(E[i][j]-G[i][j])/3))
    Z=entry(0,0)
    A=mul(mul(u,u),entry(1,1))
    B=mul(mul(v,v),entry(2,2))
    C=mul(mul(u,v),entry(1,2))
    a=add(Z,A,B,scale(C,2))
    d=add(A,B,scale(C,-2))
    c=add(A,scale(B,-1))
    def floor(P):
        return min(sum(q*F(comb(k,i)*comb(l,j),comb(6,i)*comb(6,j)) for (i,j),q in P.items())
                   for k,l in product(range(7),repeat=2))
    aa=F(157565 if e<1 else 181738,10**6)
    rr=F(150975 if e<1 else 177172,10**6)
    poly=add(mul(add(a,scale(one,-rr)),d),scale(mul(c,c),-1))
    print('margins trillionths',*[int(q*10**12) for q in [floor(a)-aa,floor(d),floor(poly)]])
    assert min(floor(a)-aa,floor(d),floor(poly))>F(1,10**12)
    risk=2/aa+1/rr
    print('triple upper millionths',int(risk*10**6)+1,'saving lower ppm',int((1-risk/lower)*10**6))
