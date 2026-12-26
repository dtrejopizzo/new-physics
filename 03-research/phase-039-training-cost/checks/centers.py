"""Shared planar calibration score bound. Exact arithmetic after price selection."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from runpy import run_path
from math import isqrt

def check(ok):
    if not ok:
        raise ArithmeticError("shared information bound")

def source(name,digest):
    p=Path(__file__).resolve().with_name(name)
    check(sha256(p.read_bytes()).hexdigest()==digest)
    return p

old=run_path(str(source("geometry.py","fdfc0143a37686ddcd82b20d1a4d439b1705c049fa396f95c1a0308526b03035")))
fc,tb,G,J,I,block,forms,mul,add,positive=[old[k] for k in "fc tb G J I block forms mul add positive".split()]
Q=10**10
S=10**16
P=10**5
grid=128
bound=9*grid//4
step=Q//grid
check(step*grid==Q)
unit=P*S*Q*Q

def adj(A):
    return list(map(list,zip(*A)))

def pos(V):
    a,b,c,x,y,z,t,h,k=V
    return (a>0 and a*b>x*x+y*y and
            a*b*c+2*((x*h-y*k)*z+(x*k+y*h)*t)>
            c*(x*x+y*y)+a*(h*h+k*k)+b*(z*z+t*t))

def vec(A):
    return [A[0][0],A[1][1],A[2][2],A[0][1],A[3][1],A[0][2],A[3][2],A[1][2],A[4][2]]

def upper(raw,cols,radius):
    costs=source('centers.txt','7517a40f1bc7359cfc8bd6a44914ab006837d72863b1c824b9d0d3302aa41272').read_text().splitlines()
    check(len(costs)==8625 and len(raw)==8626)
    sums=[[0]*9 for _ in range(6)]
    diff=[[[0]*27 for _ in range(2*bound+2)] for _ in range(2*bound+1)]
    for row,entry in zip(raw,costs):
        p=sum(x*y for x,y in zip(fc["d"],row))/fc["tr"]
        H=[int(Q*round(sum(x*y for x,y in zip(w,row[1:]))/p,10)) for w in fc["L"]]
        if max(map(abs,H))>2*Q:
            continue
        cost,l,a,b,c,d=map(int,entry.split())
        check(0<=cost<=1240000 and 2200<=l<=92000 and max(map(abs,(a,b,c,d)))<=25000)
        A=[round(S*x) for x in forms(row)]
        # First entry is the penalty multiplier. The second includes the fixed price.
        t=P-l
        weights=[F(t,l), F(t*(a*a+b*b)+P*(c*c+d*d),l*P*P)-F(t*cost,P*10**6),
                 F(t*a,l*P),F(t*b,l*P),F(c,l),F(d,l)]
        for total,w in zip(sums,weights):
            z=round(S*w)
            for i,val in enumerate(A):
                total[i]+=val*z
        x,y=H[0]-a*(Q//P),H[1]-b*(Q//P)
        value=cost*(Q*Q//10**6)
        width=isqrt(value)
        scaled=[t*w for w in A]
        for k in range(max(-bound,-((width-x)//step)),min(bound,(x+width)//step)+1):
            V=value-(k*step-x)**2
            span=isqrt(V)
            i=max(-bound,-((span-y)//step))
            j=min(bound,(span+y)//step)
            if i>j:
                continue
            lo=diff[k+bound][i+bound]
            hi=diff[k+bound][j+bound+1]
            for index,z in enumerate((V-y*y,2*step*y,-step*step)):
                for m,entry in enumerate(scaled):
                    h=z*entry
                    lo[9*index+m]+=h
                    hi[9*index+m]-=h
    L,D,D1,D2,E1,E2=[block([F(x,S*S) for x in v]) for v in sums]
    C1,C2,U,_,V=map(block,cols)
    R=block(forms(raw[-1]))
    diag=block([F(".000001"),F(".61"),F(".558"),0,0,0,0,0,0])
    positive(add((1,R),(-1,diag),(-F("1e-7"),I)))
    skew=F(".048")
    penalty=block([0,F(".00413"),F(".00378"),0,0,0,0,0,0])
    check(skew**2<F(".00413")*F(".558") and skew**2<F(".00378")*F(".61"))
    ii=[[F(int(i==j+3)-int(j==i+3)) for j in range(6)] for i in range(6)]
    K1=[[F(0)]*6 for _ in range(6)]
    for i in [1,4]:
        K1[i][i+1]=-skew
        K1[i+1][i]=skew
    K2=mul(ii,block([0,0,0,0,0,0,0,skew,0]))
    base=add((1,U),(1,V),(1,D),(2,penalty))
    for C,X,Y,K in [(C1,D1,E1,K1),(C2,D2,E2,K2)]:
        A=mul(J,C)
        left=add((1,adj(K)),(-1,X),(1,mul(ii,Y)))
        T=mul(left,A)
        base=add((1,base),(-1,mul(C,A)),(1,mul(adj(A),mul(L,A))),(1,T),(1,adj(T)))
    guard=F(".0001")
    Z=add((2*radius**2-F(4,grid**2),G),(-1,base),(-guard,I))
    check(Z==adj(Z))
    M=[round(x*unit) for x in vec(Z)]
    for row in diff:
        coef=[0]*27
        for y,v in zip(range(-bound,bound+1),row):
            coef=[a+b for a,b in zip(coef,v)]
            check(pos([M[j]-8*(coef[j]+y*(coef[9+j]+y*coef[18+j])) for j in range(9)]))
    print("grid",2*bound+1,"shared radius x 1e6",int(radius*10**6))


def count(radius,N):
    pi0,pi1=F("3.14159"),F("3.142")
    h,u,s,b,lower,upper=[old[k] for k in "h u s b lower upper".split()]
    T=F("2.75")
    z=F(".056")
    A=F(".784821")
    M=8*h*h*(radius/u)**2*N
    c=s/(4*h*h)
    d=F(".19")
    D=2*b+M+d
    check(46<D<47 and z*z*s>h*h)
    check(pi1*T*T/A*upper(F('3.5'))<1)
    check(2*pi1/(D*A*b)<F(".044") and 1/(D/(4*pi1))+A*upper(D*A/(4*pi1))<F(".5"))
    check(upper(F(1))<F(".368"))
    # Certified moment exponent choices at every radius.
    rates=[(13,60,6112),(15,55,5668),(17,50,5288),(20,45,4958),
           (22,40,4669),(25,36,4462),(28,32,4274),(31,28,4101),
           (34,24,3942),(38,20,3795),(40,18,3726),(43,16,3660),
           (46,14,3596),(50,12,3534),(56,10,3474),(64,8,3416),
           (78,6,3360),(200,4,3306)]
    blocks=200
    cost=0
    previous=0
    for last,q,num in rates:
        k=F(num,10**6)
        check(q*z*z/(1-T*z)**2<2)
        a=1+k*T*T
        check(k/a*(c/a-q/(2*(1-T*z)))>F(".25"))
        check(M*a<49 and last>previous)
        for i in range(previous,last):
            left=T*T*i/blocks
            right=T*T*(i+1)/blocks
            arg=b*left/2-q*(M*k*right-d)
            check(0<arg<16)
            cost+=1+int(F(".368")*upper(arg)*10**15/q)
        previous=last
    check(previous==blocks)
    penalty=F(".044")*b*T*T*cost/(2*blocks*10**15)
    boundary=upper(b*T*T/2)*(1+pi1*T*7)
    floor=lower(D*A/(4*pi0))-penalty-boundary
    ceiling=F(".05")+F(".95")*upper(b*old["R"]**2/2)
    print("integrated penalty x 1e9 <=",1+int(10**9*penalty))
    print("failure x 1e9 >=",int(10**9*floor),"required <=",1+int(10**9*ceiling))
    check(floor>ceiling)
    print("excludes",N,"PASS")

def main():
    raw,_=tb["setup"]()
    cols=fc["moments"](raw)
    radius=F(".3674")
    upper(raw,cols,radius)
    count(radius,35700000)

if __name__=="__main__":
    main()
