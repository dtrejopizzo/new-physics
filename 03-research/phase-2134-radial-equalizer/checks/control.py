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
Z=10**32
def trial(b,A,n=512):
    # b,A in units 1/Z. Floor the recurrence to keep all residuals nonnegative.
    p=[b]
    s=[b]
    rest=Z-b
    for i in range(1,n+1):
        w=sum(2*p[j]*p[i-j]+s[j]*s[i-j] for j in range(1,i))
        w+=A*sum(p[j]*p[i-1-j] for j in range(i))//Z
        y=w//(2*(3+2*i)*(Z-b))
        p.append(y)
        s.append((1+2*i)*y)
        rest-=s[-1]
        if rest<=0:break
    return p,rest
x=root(F(1,100000))
xu=x+F(1,D)
eps=F(1,50000)
for idx,(e,y) in enumerate([(F(9,10),F(157,200)),(F(1),F(33,40))]):
    A=blocks(e,y,*corners[0])
    H=solve(A)
    mat=[row[:] for row in A[0]]
    for i in range(8):
        mat[i][i]-=F(1,10**8)
        assert mat[i][i]>0
        for j,k in product(range(i+1,8),repeat=2):
            mat[j][k]-=mat[j][i]*mat[i][k]/mat[i][i]
    trace=sum(v*A[t+1][i][j] for t,row in enumerate(H) for v,(i,j) in zip(row,pairs))+F(1,10**90)

    exact=N*trace*xu/(3*(1-xu))
    A=int(exact*Z)+1
    left,right=0,Z//5
    for _ in range(24):
        b=(left+right)//2
        if trial(b,A)[1]>0:left=b
        else:right=b
    p,d=trial(right,A)
    assert d<=0 and 0<right<Z and all(j>=0 for j in p)
    q=3*F(Z-right,Z)**2
    assert q>2
    lo=q*x*Z/A
    print('capture',e,'A upper scaled 1e9',A*10**9//Z+1,'barrier intercept scaled 1e9',right*10**9//Z,'degree',len(p)-1)
    profiles=[]
    for i in range(1,10):
        b=left-i*Z//20000
        p,d=trial(b,A)
        assert d>0 and sum(p)<Z
        v=F(2*(Z-sum(p))**2+d*d,Z**2)+F(A,Z)*F(sum(p),Z)**2
        profiles.append((v,b))
    top,b=min(profiles)
    hi=top*xu*Z/A
    assert lo<hi and hi<lo*F(10008,10000)
    print('trial intercept scaled 1e9',b*10**9//Z,'relaxation outward trillionths',int(lo*10**12),int(hi*10**12)+1)
    base=F([193099598,168686741][idx],10**12)
    joint=F([193037075,168630605][idx],10**12)
    robust=(1-eps)*lo+eps*x*(1-F(4,10**8))
    assert robust<joint<base<F(15,1000)**2
    print('robust floor trillionths',int(robust*10**12),'relative saving ceiling basis points',int((1-robust/base)*10000)+1)
