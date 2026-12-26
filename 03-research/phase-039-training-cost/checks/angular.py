"""Joint information loss with interleaved directions and adaptive probes."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from runpy import run_path


def check(ok):
    if not ok:
        raise ArithmeticError("likelihood loss check")


def source(name,digest):
    base=Path(__file__).resolve().parent
    path=base / Path(name).name
    if not path.is_file():
        path=base.parent.parent / name
    check(sha256(path.read_bytes()).hexdigest()==digest)
    return path


loss=run_path(str(source("phase-039-training-cost/checks/loss.py",
    "00ba868829cd0bf85d33c952f3ec0c8fb01974a639b2c2a70e81b85d41a6a99f")))
fc,G,dirs,forms,mul,positive,block,sharp=[loss[k] for k in ("fc","G","dirs","forms","mul","positive","block","sharp")]
scale=10**18
grid=64


def prices(hist):
    n=len(hist)
    table=[]
    for j in range(n):
        row=[0]*(j+1)
        z=[0]*27
        for i in range(j,-1,-1):
            z=[x+y for x,y in zip(z,hist[i])]
            row[i]=loss["pivot"](z)
        table.append(row)
    prev=[0]+[2*scale]*n
    for _ in range(8):
        prev=[0]+[min(prev[i]+x for i,x in enumerate(row)) for row in table]
    return F(prev[n],scale)


def collect(raw):
    hist=[{} for _ in range(3)]
    points=[]
    columns=[[0]*9 for _ in range(5)]
    for i,row in enumerate(raw):
        p=sum(x*y for x,y in zip(fc["d"],row))/fc["tr"]
        check(p>0)
        a,b=[round(sum(x*y for x,y in zip(v,row[1:]))/p,10) for v in fc["L"]]
        check(a*a+b*b<49)
        ar=[round(scale*x) for x in forms(row)]
        for r,h in enumerate((a,b,a*a,2*a*b,b*b)):
            for k,z in enumerate(ar):
                columns[r][k]+=round(h*z)
        if i==len(raw)-1:
            continue
        points.append((a,b,ar))
        for j,(x,y) in enumerate(dirs[::2]):
            h=x*a+y*b
            if abs(h)>2:
                continue
            left=h*grid//1
            for index in [left,left+1]:
                lattice=F(index,grid)
                weight=1-abs(h*grid-index)
                if weight==0:
                    continue
                v=hist[j].setdefault(index,[0]*27)
                for k,z in enumerate(ar):
                    u=round(weight*z)
                    v[k]+=u
                    v[k+9]+=round(u*lattice)
                    v[k+18]+=round(u*lattice*lattice)
    return [[v[i] for i in sorted(v)] for v in hist],[[F(x,scale) for x in r] for r in columns],points


I=[[F(i==j) for j in range(6)] for i in range(6)]


def combine(*terms):
    return [[sum(k*A[i][j] for k,A in terms) for j in range(6)] for i in range(6)]


def check_pencil(Z,A,R):
    guard=F(".00002")
    for sign in (-1,1):
        positive(combine((2,R),(sign,A),(-guard,I)))
    unit=10**12
    A,R,Z=[[[round(x*unit) for x in row] for row in M] for M in [A,R,Z]]
    m=256
    for t in range(-m,m+1):
        H=[[m*m*(Z[i][j]-int(i==j)*20000001)-m*t*A[i][j]+t*t*R[i][j]
            for j in range(6)] for i in range(6)]
        positive([[F(x) for x in row] for row in H])


def upper(j,cols,price,rejection,r):
    x,y=dirs[2*j]
    a,b,c,d,g=cols
    C=block([x*u+y*v for u,v in zip(a,b)])
    B=block([x*x*u+x*y*v+y*y*z for u,v,z in zip(c,d,g)])
    L=list(map(F,[".34",".36",".28"]))[j]
    E=[[F(i==k and i%3==0) for i in range(6)] for k in range(6)]
    Q=combine((1,I),(-1,G))
    J=combine((1,I),(1,Q),(1,mul(Q,Q)),(1,mul(Q,mul(Q,Q))))
    R=block(forms(rejection))
    bright=combine((1,G),(-1,R))
    CJC=mul(C,mul(J,C))
    lossC=mul(mul(C,J),mul(bright,mul(J,C)))
    A=combine((1,mul(C,mul(J,R))),(1,mul(R,mul(J,C))))
    Z=combine((r*r-F(1-L,4*grid**2),G),(-1,B),(2,CJC),(-1/L,lossC),((1-L)*price,E))
    check_pencil(Z,A,R)



def vec(A):
    return [A[0][0],A[1][1],A[2][2],A[0][1],A[3][1],A[0][2],A[3][2],A[1][2],A[4][2]]


def pos(V):
    a,b,c,x,y,z,t,h,k=V
    return (a>0 and a*b>x*x+y*y and
            a*b*c+2*((x*h-y*k)*z+(x*k+y*h)*t)>
            c*(x*x+y*y)+a*(h*h+k*k)+b*(z*z+t*t))


def joint(cols,rejection,points,r):
    # Quadratic range updates in the second facility coordinate.
    from math import isqrt
    side=64
    radius=2*side
    Q=10**10
    step=Q//side
    check(step*side==Q)
    unit=scale*100*Q*Q
    difference=[[[0]*27 for _ in range(2*radius+2)] for _ in range(2*radius+1)]
    price=[0]*9
    for a,b,M in points:
        x,y=int(a*Q),int(b*Q)
        check(x==a*Q and y==b*Q)
        if max(abs(x),abs(y))>2*Q:
            continue
        value=4*Q*Q+15*(x*x+y*y)
        for j,h in enumerate(M):
            price[j]+=value*h
        width=isqrt(value//100)
        for k in range(max(-radius,-((width-x)//step)),min(radius,(x+width)//step)+1):
            V=value-100*(k*step-x)**2
            span=isqrt(V//100)
            i=max(-radius,-((span-y)//step))
            j=min(radius,(span+y)//step)
            if i>j:
                continue
            lo=difference[k+radius][i+radius]
            hi=difference[k+radius][j+radius+1]
            for index,z in enumerate((V-100*y*y,200*step*y,-100*step*step)):
                for m,c in enumerate(M):
                    h=z*c
                    lo[9*index+m]+=h
                    hi[9*index+m]-=h
    A,B,U,_,V=map(block,cols)
    L=F(".4")
    D=block([F(x,unit) for x in price])
    Qm=combine((1,I),(-1,G))
    J=combine((1,I),(1,Qm),(1,mul(Qm,Qm)),(1,mul(Qm,mul(Qm,Qm))))
    R=block(forms(rejection))
    M=combine((1,G),(-1,R))
    def gain(C):
        return combine((1,mul(C,mul(J,C))),
            (1-1/L,mul(mul(C,J),mul(M,mul(J,C)))))
    H=combine((r*r-2*(1-L)/side**2,G),(-F(1,2),U),(-F(1,2),V),
              (F(1,2),gain(A)),(F(1,2),gain(B)),((1-L)/2,D),(-F(".00002"),I))
    Z=[round(x*unit*5) for x in vec(H)]
    for row in difference:
        coeff=[0]*27
        for y,step_v in zip(range(-radius,radius+1),row):
            coeff=[x+y for x,y in zip(coeff,step_v)]
            dis=[Z[j]-12*(coeff[j]+y*(coeff[9+j]+y*coeff[18+j])) for j in range(9)]
            check(pos(dis))
    print("shared grid",2*radius+1,"radius x 1e6",int(r*10**6),flush=True)


def expminus(x):
    # exp(-x) >= degree-41 polynomial.
    check(0<=x<=11)
    v=F(1)
    for k in range(41,0,-1):
        v=1-v*x/k
    check(v>0)
    return v


def adaptive(n,bounds,r):
    d=4*F(".0001965")**2
    a=(r/F(".3958"))**2
    b=sum((q/F(".3958"))**2 for q in bounds)/3
    check(0<a<b<1 and max(bounds)<F(".3958"))
    from math import factorial
    check(F(11**42,factorial(42))<F(".001"))
    # FCH1 variance steps h_n lie in [.96d,1.01d].
    check(min(bounds)**2>F(".96")*F(".3958")**2)
    check(2*F(".0001965")**2/(F(".055")**2)<F(".000053")/2)
    check(F(".000053")/(d*F("1.1"))-3>100)
    gap=0
    stride=100000
    for k in range(1,51):
        first,last=(k-1)*stride,k*stride
        lo=F(".0185")+(n-last)*F(".96")*d
        hi=F(".0185")+(n-first)*F("1.01")*d
        check(lo>=3)
        # Uniform pair loss from opposite likelihoods under the center.
        M=2*a*d*last/(1-F(".055")**2)
        y=F(".753")
        K=expminus(hi/2+y*y/(2*lo))/fc["pack"]["high"](2*F("3.142")*hi)
        survival=expminus((1+y/lo)*M+M*M/(2*lo))
        x=3*lo-2*M-2
        check(0<x<11)
        tail=6*(expminus(x)+F(".001"))
        gap+=stride*d*(b-a)*K*max(0,survival-tail)
    print("joint increment x 1e12 >=",int(gap*10**12))
    return gap


def main():
    tb=run_path(str(source("phase-035-alphabet/checks/table.py",
        "5527c6f7361ef358bfcab4a421651f1150e622f4780b4419f0d4f5472d98a286")))
    raw,_=tb["setup"]()
    check(len(raw)==8626)
    hist,cols,points=collect(raw)
    r=F('.382')
    joint(cols,raw[-1],points,r)
    bounds=list(map(F,[".3915",".39195",".3914"]))
    for j,target in enumerate(bounds):
        cost=prices(hist[j])
        print("angle",60*j,"bins",len(hist[j]),"price x 1e9 >=",int(cost*10**9),flush=True)
        upper(j,cols,cost,raw[-1],target)
    total=0
    n=26700000
    for target in bounds:
        rat=target/F(".3958")
        B,T=sharp(n,F(".000053")*rat**2,F(".0001965")*rat)
        print("ratio x 1e9 <=",1+int(rat*10**9),"overlap x 1e12 >=",int(B*10**12))
        total+=B
    print("separate average x 1e12 >=",int(total*10**12/3),"ceiling x 1e12 <=",1+int(T*10**12))
    gap=adaptive(n,bounds,r)
    check(total+3*gap>3*T)
    print("excludes",n,"joint average x 1e12 >=",int((total/3+gap)*10**12))
    print("PASS")


if __name__=='__main__':
    main()
