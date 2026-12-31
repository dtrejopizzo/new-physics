from fractions import Fraction as F
from functools import lru_cache
alpha=F(43,25)
D0=alpha+1
V0=F(199,150)+F(9,50)
cross=F(2,5)
assert F(9,50)-cross**2==F(1,50)
det=D0*V0-cross**2
@lru_cache(None)
def value(x,y,odd):
    diag=[1,2,F(1,2)] if odd else [1,2,F(1,2),1,F(1,2),F(1,16)]
    n=len(diag)
    A=[[F(d*(i==j)) for j in range(n)]+[F(i==0)] for i,d in enumerate(diag)]
    for s,q in [(1,x),(-1,y)]:
        t=q/(1-q)
        l=[0,-s,0,-1,1,0]
        z=[0,0,F(-s,2),0,F(-1,2),F(1,2)]
        c=[-s,-1,1,0,0,0]
        for i in range(n):
            for j in range(n):
                A[i][j]+=t*((V0*l[i]*l[j]+D0*z[i]*z[j]-cross*(l[i]*z[j]+l[j]*z[i]))/det+c[i]*c[j]/alpha)
    for i in range(n):
        assert A[i][i]>0
        A[i]=[v/A[i][i] for v in A[i]]
        for j in range(n):
            if i!=j:A[j]=[v-A[j][i]*u for v,u in zip(A[j],A[i])]
    return A[0][-1]
def mean(x,y):
    return (value(x,y,True)+value(x,y,False))/2
counts=[0,0,0]
def check(x,y,h):
    if x+h<=y:
        counts[0]+=1
    elif y>=F(4,5):
        assert alpha/4/F(4,5)<F(277,500)
        counts[1]+=1
    elif mean(x,y)<F(277,500)*(2-x-y-2*h):
        counts[2]+=1
    else:
        assert h>F(1,4096),(x,y,h)
        for i in (0,1):
            for j in (0,1):
                check(x+i*h/2,y+j*h/2,h/2)
print('five active in six upper',mean(F(4,5),F())*5/6)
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
    tests=[]
    for side,op,i,j in product(range(2),(D,V,C),range(4),range(4)):
        out=dual(op,4*side+i,4*(1-side)+j)
        tests.append((side,op,i,j,{k:v*(2 if op==V else 1) for k,v in out.items()}))
    checked=0
    for side,op,i,j,g in tests:
        for other,op2,k,l,v in tests:
            direct=reverse=F()
            for (x,z),t in g.items():
                direct+=W[x]**2*t*v.get((x,z),0)/(W[x]+W.get(z,0))
                reverse+=W[x]*W.get(z,0)*t*v.get((z,x),0)/(W[x]+W.get(z,0))
            assert direct==((alpha if op!=V else F(199,150))*h if g is v else 0)
            pred=0
            if side!=other and (i,j)==(l,k) and C not in (op,op2):
                pred=h*(cross if op!=op2 else 1 if op==D else F(9,50))
            assert reverse==pred,(side,op,op2,i,j,k,l,reverse,pred)
            checked+=1
    print('ordered Gram comparisons',checked)
test(2,F(4,5))
check(F(),F(),F(1))
print('reflected, corner, enclosed',counts)
