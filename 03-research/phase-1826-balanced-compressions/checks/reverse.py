from fractions import Fraction as F
from functools import lru_cache
alpha=F(43,25)
beta=F(71,25)
@lru_cache(None)
def value(x,y,odd):
    diag=[1,2,F(1,2)] if odd else [1,2,F(1,2),1,F(1,2),F(1,16)]
    n=len(diag)
    A=[[F(d*(i==j)) for j in range(n)]+[F(i==0)] for i,d in enumerate(diag)]
    for s,q in [(1,x),(-1,y)]:
        t=q/(1-q)
        b1=alpha if odd else beta
        b2=F(199,150) if odd else beta
        for v,m in [([0,-s,0,-1,1,0],b1),([-s,-1,1,0,0,0],alpha),([0,0,-s,0,-1,1],4*b2)]:
            for i in range(n):
                for j in range(n):
                    A[i][j]+=t*v[i]*v[j]/m
    for i in range(n):
        assert A[i][i]>0
        A[i]=[v/A[i][i] for v in A[i]]
        for j in range(n):
            if i!=j:
                A[j]=[v-A[j][i]*u for v,u in zip(A[j],A[i])]
    return A[0][-1]
def mean(x,y):
    return (value(x,y,True)+value(x,y,False))/2
def check(a,b):
    if mean(a,F())<=F(5,9)*(2-b):
        return 1
    assert b-a>F(1,4096)
    mid=(a+b)/2
    return check(a,mid)+check(mid,b)
print('closed intervals',check(F(),F(1)))
print('five active in six upper',mean(F(4,5),F())*5/6)
assert mean(F(4,5),F())*5/6<F(5,9)
from itertools import product
from collections import defaultdict

def test(m,e):
    a=(1<<m)-1
    b=a<<m
    step=2*m
    d=2*step
    r=e/(1-e)
    w={}
    for x in range(1<<step):
        if x&a and x&b:
            continue
        j=bin(x).count('1')
        w[x]=e**j*(1-e)**(m-j)/(2 if j else 1)
    W={x+(y<<step):w[x]*w[y] for x,y in product(w,repeat=2)}
    assert sum(W.values())==1
    def act(x,i,create):
        if bool(x>>i&1)==create:
            return None,0
        return x^(1<<i),(-1)**bin(x% (1<<i)).count('1')
    def C(x,i):
        shift=i//step*step
        if x>>shift & (a|b) not in (a,b):
            return None,0
        y,s=act(x^((a|b)<<shift),i,False)
        return y,-s
    def V(x,i):
        if bin(x>>(i//4*4)&15).count('1')!=1:
            return None,0
        return act(x,i,False)
    def dual(op,i,j):
        out=defaultdict(F)
        for x in W:
            y,s=act(x,j,True)
            if y in W:
                z,t=op(y,i)
                if t: out[x,z]+=s*t*W[y]/W[x]
            y,s=op(x,i)
            if s:
                z,t=act(y,j,True)
                if t: out[x,z]-=s*t
        return out
    pairs=list(product(range(8),repeat=2))
    h=e**2/2
    def D(x,i):
        if bin(x>>(i//4*4)&15).count('1')!=2:
            return None,0
        return act(x,i,False)
    # Basis in each direction with a plus recipient and plus or minus donor
    tests=[]
    for side,op,sign,i,j in product(range(2),(D,V),(1,-1),range(2),range(2)):
        out=defaultdict(F)
        for a0,b0 in product(range(2),repeat=2):
            for key,t in dual(op,4*side+i+2*a0,4*(1-side)+j+2*b0).items():
                out[key]+=sign**a0*t
        tests.append((side,op,sign,i,j,out))
    checked=0
    for side,op,sign,i,j,g in tests:
        if sign==1: continue
        factor=F(43,25) if op==D else F(199,150)
        weight=h if op==D else h/4
        for other,op2,sg,k,l,v in tests:
            direct=reverse=F()
            for (x,z),t in g.items():
                direct+=W[x]**2*t*v.get((x,z),0)/(W[x]+W.get(z,0))
                reverse+=W[x]*W.get(z,0)*t*v.get((z,x),0)/(W[x]+W.get(z,0))
            assert reverse==0
            assert direct==(4*factor*weight if g is v else 0)
            checked+=1
    print('ordered Gram comparisons',checked)
test(2,F(4,5))

# Loss split control, with corrected weight of zero-ratio recipients.
def split(eta):
    r=eta/(1-eta)
    A=1-eta/2-(1-eta)**2-eta*(1-eta)/2+(1-eta)**2*(1+r/2)**2*F(2,3)+eta*(1-eta)*(1+r)**2/4
    B=1+r/2-eta**2/4
    def axis(odd):
        diag=[1,2,2/r] if odd else [1,2,2/r,1,2/r,1/r**2]
        n=len(diag)
        M=[[F(d*(i==j)) for j in range(n)]+[F(i==0)] for i,d in enumerate(diag)]
        for s,t in [(1,F(4)),(-1,F())]:
            for v,m,b in [([0,-s,0,-1,1,0],B,1),([-s,-1,1,0,0,0],A,1),([0,0,-s,0,-1,1],B,r)]:
                k=(t/m+(1+t)*(eta*5/4-1))/b
                for i in range(n):
                    for j in range(n):
                        M[i][j]+=k*v[i]*v[j]
        for i in range(n):
            M[i]=[v/M[i][i] for v in M[i]]
            for j in range(n):
                if i!=j:M[j]=[v-M[j][i]*u for v,u in zip(M[j],M[i])]
        return M[0][-1]
    return (axis(True)+axis(False))/2*(eta*5/4)**2
assert split(F(4,5))==F(28136680045,48699763854)*6/5
assert all(split(F(i,100))>F(2,3) for i in range(80,100,2))
print('split failures',10)
