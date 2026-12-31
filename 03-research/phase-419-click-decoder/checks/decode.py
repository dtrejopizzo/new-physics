"""Post-thinning alphabet: 0 null, 1..5,6..8,9 in chronological bin order."""
from fractions import Fraction as F
from math import isqrt
from secrets import randbelow
# Inputs: diagonal, then real/imaginary parts of entries 01,12,02.
Q=10**12
P=10**40
def roots():
    x=0
    for _ in range(10):
        x=isqrt(P*(P+x)//2)
    y=isqrt(P*P-x*x)
    u,v=P,0
    out=[]
    for j in range(4096):
        out.append((u*Q//P,v*Q//P))
        u,v=(u*x-v*y)//P,(u*y+v*x)//P
    return out
z=roots()
table=[(u,v,*z[2*j%4096]) for j,(u,v) in enumerate(z)]
def score(x,y):
    def coeff(i):
        a,b=x[i:i+2]
        c,d=y[i:i+2]
        return a*c+b*d,b*c-a*d
    a,b=coeff(3)
    c,d=coeff(5)
    e,f=coeff(7)
    a+=c
    b+=d
    cross=max(a*u+b*v+e*w+f*t for u,v,w,t in table)
    return Q*(sum((x[i]-y[i])**2 for i in range(3))+
              2*sum(x[i]**2+y[i]**2 for i in range(3,9)))-4*cross
def survivors(rows,r):
    assert len(rows)>3*r
    assert all(len(x)==9 and all(type(v)==int for v in x) for x in rows)
    pairs=sorted(((score(x,y),i,j) for i,x in enumerate(rows)
                  for j,y in enumerate(rows[:i])),reverse=True)
    live=set(range(len(rows)))
    for _,i,j in pairs:
        if not r: break
        if i in live and j in live:
            live.difference_update((i,j))
            r-=1
    return sorted(live)

def root(x):
    return F(isqrt(x*P**2//1),P)
def atan(q):
    return sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(32))
pi=F(round((16*atan(5)-4*atan(239))*P),P)
x,y,z=F(31,100),F(9,25),F(73,200)
u,v,c=1-x,1-y-z,F(2,5)
def trig(L,j):
    j%=L
    if j==0: return F(1),F(0)
    if j>L//2:
        a,b=trig(L,-j)
        return a,-b
    a=-F(1,2) if L==3 else ((1 if j==1 else -1)*root(F(5))-1)/4
    return a,root(1-a*a)
def weight(L,j,k):
    a,b=trig(L,k*(L//2-j))
    s=trig(L,k*pow(2,-1,L))[1]
    factor=pi*k/(L*abs(s)*c)
    return a*factor,b*factor
def letter(i):
    if not i: return (0,)*9
    l,j,L=(0,i-1,5) if i<=5 else (1,i-6,3) if i<=8 else (2,0,1)
    d=F(l==2)/c/v
    b=(F(l==1)/c-z*d)/u
    a=F(l==0)/c-x*b-y*d
    zero=(F(0),)*2
    h=tuple(t/root(u*z) for t in weight(L,j,1)) if l==1 else zero
    f=tuple(t/root(x) for t in weight(L,j,1)) if l==0 else tuple(-root(y)*t for t in h)
    g=tuple(t/root(y) for t in weight(L,j,2)) if l==0 else zero
    return tuple(round(t*P) for t in (a,b,d)+f+h+g)
W=[letter(i) for i in range(10)]
def block(data):
    return tuple(round(F(sum(W[i][j] for i in data)*Q,len(data)*P)) for j in range(9))

def det(X):
    a,b,d,e,f,g,h,i,j=X
    return (a*b*d-a*(g*g+h*h)-b*(i*i+j*j)-d*(e*e+f*f)
            +2*((e*g-f*h)*i+(e*h+f*g)*j))
def positive(X):
    a,b,d,e,f,g,h,i,j=X
    return (min(a,b,d)>=0 and a*b>=e*e+f*f and b*d>=g*g+h*h
            and a*d>=i*i+j*j and det(X)>=0)
def shift(X,t):
    return [a+t if i<3 else a for i,a in enumerate(X)]
def normal(X):
    # Adjugate via cubic central differences.
    out=[]
    for i in range(9):
        Y=X.copy()
        Y[i]+=1
        m=det(Y)
        Y[i]-=2
        out.append((m-det(Y))//(2 if i<3 else 4))
    return out
def physical(row,gain):
    X=[round(F(t)/gain) for t in row]
    X=shift(X,(Q-sum(X[:3]))//3)
    X[2]=Q-X[0]-X[1]
    steps=0
    while not positive(shift(X,Q//1000)):
        low,high=Q//1000,32*Q
        while high-low>1:
            mid=(low+high)//2
            if positive(shift(X,mid)): high=mid
            else: low=mid
        A=normal(shift(X,high+1))
        s=sum(A[:3])
        k=sum((1 if i<3 else 2)*a*b for i,(a,b) in enumerate(zip(A,X)))
        assert s>0 and k<0
        X=[t-round(F(k*(3*a-(s if i<3 else 0)),3*s*s)) for i,(a,t) in enumerate(zip(A,X))]
        X[2]=Q-X[0]-X[1]
        steps+=1
        assert steps<1000000
    Y=shift(X,Q//1000)
    assert positive(Y)
    return tuple(F(t,sum(Y[:3])) for t in Y),steps

def decode(data,pick=randbelow):
    if len(data)!=100000 or any(type(i)!=int or not 0<=i<=9 for i in data):
        raise ValueError('expected 100000 integer letters 0..9')
    gain=max(F(4,5),min(F(1),F(100000-data.count(0),100000)/c))
    rows=[block(data[j*2222:(j+1)*2222]) for j in range(45)]
    live=survivors(rows,8)
    j=live[pick(len(live))]
    state,n=physical(rows[j],gain)
    return state,j,n

if __name__=='__main__':
    for i in range(10):
        D,n=physical(block([i]),F(4,5))
        assert positive(D) and sum(D[:3])==1
        if not i: assert max(abs(t-F(1,3)) for t in D[:3])<=F(2,Q)
        print('constant letter',i,'cuts',n)
    # rho_01 = -i/2. Integrate sin(2*pi*u) by differences of endpoint cosines.
    batch=[]
    for j in range(5):
        area=(trig(5,j+1)[0]-trig(5,j)[0])/(2*pi)
        batch.extend([j+1]*round(2222*c*F(4,5)*((1+x)/10+root(x)*area)))
    for j in range(3):
        batch.extend([6+j]*round(2222*c*F(4,5)*u/6))
    batch.extend([0]*(2222-len(batch)))
    target=(1,1,0,0,-1,0,0,0,0)
    D,j,n=decode(batch*45+[0]*10,lambda length: length//2)
    err=sum((1 if i<3 else 2)*(t-F(k,2))**2 for i,(t,k) in enumerate(zip(D,target)))
    assert err<F(1,1000) and positive(D) and sum(D[:3])==1
    print('histogram',[batch.count(i) for i in range(10)],'index',j,'cuts',n)
    print('squared error upper billionths',-(-err*10**9//1))
    eps=24*(F(22,7)**2/32)**9+F(22,7)/9000
    assert 2*eps/c<F(5,1000)
    assert F(113922,10**6)<F(338,1000)**2
    assert 2*100000*(c*F(16,1000))**2>8
    risk=((1+F(21,800))*F(338,1000)+F(25,10000))**2+2/F(27,10)**8
    print('risk upper millionths',-(-risk*10**6//1))
    assert risk<F(1,8)
