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
    h=tr(mm(r,C))
    tol=F(1,10**65)
    assert max(abs(t) for mat in L for row in mat for t in row)<2
    assert a-tol>F(15,100) and abs(h)-tol>F(1,100)
    # [r,L]/i has an imaginary multiplier on real axes and is real on y.
    U=[[[sign*(x-y) for x,y in zip(row,col)] for row,col in zip(mm(r,S),mm(S,r))]
       for S,sign in zip(L,(-1,1,-1))]
    dual=solve([r]+U)
    w=sum(v*U[k][i][j] for k,row in enumerate(dual) for v,(i,j) in zip(row,pairs))/3
    assert max(abs(x) for row in dual for x in row)<100
    assert tol<w<4*a
    scale=10**48
    class I:
        def __init__(self,x,y=None):
            if y is None:self.l,self.u=x*scale//1,-((-x*scale)//1)
            else:self.l,self.u=x,y
            assert self.l<=self.u
        def __add__(s,t):
            t=box(t);return I(s.l+t.l,s.u+t.u)
        __radd__=__add__
        def __neg__(s):return I(-s.u,-s.l)
        def __sub__(s,t):return s+-box(t)
        def __rsub__(s,t):return box(t)+-s
        def __mul__(s,t):
            t=box(t);v=[x*y for x in (s.l,s.u) for y in (t.l,t.u)]
            return I(min(v)//scale,-((-max(v))//scale))
        __rmul__=__mul__
        def __truediv__(s,t):
            t=box(t);assert t.l>0
            return s*I(scale**2//t.u,-((-scale**2)//t.l))
    def box(t):return t if isinstance(t,I) else I(t)
    spec=[]
    for i in (0,1,6,7):spec.append((I(r[i][i]),{(i,i):I(1)}))
    for i,j in [(2,3),(4,5)]:
        gap=root((r[i][i]-r[j][j])**2+4*r[i][j]**2)
        gap=I(gap)+I(0,1)
        mid=I(r[i][i]+r[j][j])/2
        for sign in (-1,1):
            proj={(k,l):I(int(k==l))/2+sign*(I(r[k][l])-int(k==l)*mid)/gap
                  for k,l in product((i,j),repeat=2)}
            spec.append((mid+sign*gap/2,proj))
    atoms=[]
    for (x,P),(y,Q) in product(spec,repeat=2):
        assert x.l>0
        terms=[v*u*I(T[j][k])*I(T[i][l]) for (i,j),v in P.items() for (k,l),u in Q.items()
               for T in M[1:] if T[j][k] and T[i][l]]
        if not terms:continue
        mass=2*sum(terms)/(3*(x+y))
        mass=mass+I(-1,1)
        atoms.append(((x-y)/(x+y),mass))
    A=sum(m for x,m in atoms)
    W=4*sum(m*x*x for x,m in atoms)
    for q,t in ((A,a),(W,w)):
        assert q.l<=scale*t<=q.u
    full=I(0)
    for (x,b1),(y,b2),(z,b3) in product(atoms,repeat=3):
        S=x*y+y*z+z*x
        full+=b1*b2*b3*S*S/(1+S)
    full=2*full/135
    v=W/(4*A)
    two=A*W*W/(360*(1+2*v-3*v*v))
    assert full.l>two.u
    print('capture',e,'atoms',len(atoms))
    for label,q in [('full',full),('two',two),('fraction',two/full),('relative to radial',810*full/(A*W*W))]:
        print(label,'units 1e-18',q.l//10**30,-((-q.u)//10**30))
