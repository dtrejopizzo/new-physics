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
N=96000
p=100000-N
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
    return [[int(row[k]*D) for row in m] for k in range(20,23)]
def inv(a):
    m=[row[:]+[F(i==j) for j in range(8)] for i,row in enumerate(a)]
    for i in range(8):
        assert m[i][i]>0
        m[i]=[v/m[i][i] for v in m[i]]
        for j in range(8):
            if i!=j:
                m[j]=[v-m[j][i]*w for v,w in zip(m[j],m[i])]
    return [row[8:] for row in m]
for e,y in [(F(9,10),F(157,200)),(F(1),F(33,40))]:
    base=blocks(e,y,*corners[0])
    H=solve(base)
    def h(axis,i,j):
        return F(H[axis][pairs.index((i,j))],D)
    assert base[3][0][0]<-F(1,20) and base[0][7][7]>F(1,1000)
    assert -1<h(2,0,0)<0 and h(2,7,7)==1 and h(2,2,3)>F(9,100)
    ab=root(1-y);be=root(y);L=F(99,100)
    u,v,w,z=[h(0,i,j) for i,j in [(1,2),(1,3),(4,6),(5,6)]]
    assert 0<u*u+v*v<1 and 0<w*w+z*z<1
    det=e*L*(ab+(1-e/2)*be)*u/8*e*e*L*be*w/4-e*e*L*be*v/4*e*e*L*be*z/16
    assert det>F(1,1000)
    A,B=[blocks(e,y,*c) for c in corners[1:3]]
    assert A[0]==B[0] and A[3]==B[3]
    def response(a):
        return sum(h(k,i,j)*a[k+1][i][j] for i,j in pairs for k in range(3))/3
    gap=response(B)-response(A)
    M=inv(A[0])
    X=[[x-z for x,z in zip(l,r)] for l,r in zip(B[1],A[1])]
    chi=sum(X[i][j]*M[j][k]*X[i][k] for i,j,k in product(range(8),repeat=3))
    print(e,'det gap chi',int(det*10**6),int(gap*10**6),int(chi*10**6)+1)
    assert gap>F(17,1000) and chi<F(117,1000)
    # Bound true overlap corrections in the quadratic form.
    assert max(abs(x) for row in M for x in row)<10**6
    assert 512*10**6*10**4<D
    assert F(118,1000)*100000*F(1,200)**2/(1-F(1,200))<F(3,10)
    assert F(3,10)/(1-F(3,10))<F(4,9)
    assert F(17,1000)**2/12>F(49,10000)**2
    assert (1-F(9,1000)**2/2)**600>F(97,100)
