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
    return [[int(row[k]*D) for row in m] for k in range(20,23)]
terms=[[(pairs.index((i,k)),pairs.index((k,j))) for k in range(8) if (i,k) in pairs] for i,j in pairs]
def mul(A,B):
    return [sum(A[i]*B[j] for i,j in t)//D for t in terms]
def training(e,y):
    M=blocks(e,y,*corners[0])
    H=solve(M)
    def h(j,i,k):
        return H[j][pairs.index((i,k))]
    u,w=[h(0,i,6) for i in (4,5)]
    assert u*w>0
    for i,j in product(range(4,7),repeat=2):
        assert h(1,i,j)==(1 if i<6 else -1)*h(0,i,j)
        if i<6 and j<6:assert h(0,i,j)==0
    assert h(0,6,6)==0
    x,y1=h(0,1,2),h(0,1,3)
    assert x*y1!=0
    for i,j in product(range(1,4),repeat=2):
        assert h(1,i,j)==(1 if i==1 else -1)*h(0,i,j)
        if (i==1)==(j==1):assert h(0,i,j)==0
    assert x*(h(2,3,2)*x+h(2,3,3)*y1)!=y1*(h(2,2,2)*x+h(2,2,3)*y1)
    for j in range(3):
        for i in (4,5,6):
            assert h(j,i,4)*w-h(j,i,5)*u==((w,-u,0)[i-4]*D if j==2 else 0)
    for i,k in product((4,5),repeat=2):
        assert M[0][i][k]==M[3][i][k]
    a=(w*w*M[0][4][4]+u*u*M[0][5][5])/(u*u+w*w)
    b=2*u*w*M[0][4][5]/(u*u+w*w)
    assert 0<4*b<a<F(1,10)
    var=(a-b)*(1-a+b)/b**2
    bound=(1-a)/b
    print('a b millionths, variance and range upper',int(a*10**6),int(b*10**6),int(var)+1,int(bound)+1)
    assert M[0][0][0]>F(1,4)
    assert h(2,0,0)<0
    return F(int(var)+1),bound,a-b,b

def comm(A,H):
    return [x-y for x,y in zip(mul(H,A),mul(A,H))]
def channel(A,H,j,c):
    out=A[:]
    for k in range(1,13):
        A=comm(comm(A,H),H)
        A=[int(v*(1 if j==1 else -1)*c*c/(50*k)) for v in A]
        out=[x+y for x,y in zip(out,A)]
    return out
def response(e,y,c,corner):
    M=blocks(e,y,*corner)
    H=solve(blocks(e,y,*corners[0]))
    assert all(sum(abs(v) for v in a)<20*D for a in H)
    assert all(sum(abs(v) for (i,k),v in zip(pairs,a) if i==r)<2*D for a in H for r in range(8))
    assert all(sum(abs(row[k]) for row in mat for k in range(8))<=2 for mat in M)
    t=f=l=0
    for perm in permutations(range(3)):
        for j,h in enumerate(perm):
            A=H[h]
            for i in reversed(perm[:j]):
                A=channel(A,H[i],i,c)
            def trace(k):
                return sum(F(v,D)*M[k][i][r] for v,(i,r) in zip(A,pairs))
            t+=trace(h+1)/18
            if h==2:
                f+=trace(0)/6
                l+=trace(3)/6
    return t,f,l
for e,y,A in [(F(9,10),F(157,200),631),(F(1),F(33,40),555)]:
    _,_,h,d=training(e,y)
    g=F(A-27,100)
    x=F(3162,10**6)
    assert x*x*100000<1
    assert F(2,1)*F(33,100)**13/factorial(13)*2<F(1,10**14)
    left,right=[],[]
    for i in range(61):
        c=F(9970+i,10000)
        t,f,l=response(e,y,c,corners[0])
        delta=F(1,20000)
        err=F(1,10**11)+delta*6
        assert t>err and 1-abs(f)-err-(abs(l)+err)*x/3>0
        def envelope(x,sign):
            u=c+sign*delta
            return (g*u*(t+sign*err)-1)*x/3+g*u*(1-f+sign*err-(l-sign*err)*x/3)/N+F(27,100)/d*(1-2*h)*u*(t+sign*err)*x/(3*N)
        for sign,roots in [(-1,left),(1,right)]:
            a,b=envelope(0,sign),envelope(x,sign)
            assert a>F(50,10**6) and b<0
            roots.append(x*a/(a-b))
        if i==0:
            for sign in (-1,1):
                a,b=envelope(0,sign),envelope(x,sign)
                print('low gain bracket',sign,'cross billionths',a*10**9//1,b*10**9//1)
    print('transition radius millionths',isqrt(int(min(left)*10**12)),isqrt(int(max(right)*10**12))+1)
