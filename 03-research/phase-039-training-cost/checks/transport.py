"""Conditional comparison for eight bright labels. Exact arithmetic."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from runpy import run_path


def check(ok):
    if not ok:
        raise ArithmeticError("conditional comparison")


def source(name,digest):
    path=Path(__file__).resolve().parent / name
    check(sha256(path.read_bytes()).hexdigest()==digest)
    return path


old=run_path(str(source("angular.py",
    "85ab785aa78664325d2388d23cdda99e4114a93620c37ed2851a8a35b6c9244b")))
fc,G,forms,mul,block,sharp,combine,vec,pos,I,scale=[old[k] for k in
    ("fc","G","forms","mul","block","sharp","combine","vec","pos","I","scale")]
high,low=fc["pack"]["high"],fc["pack"]["low"]


def joint(cols,rejection,points,r):
    # Quadratic range updates in the second facility coordinate.
    from math import isqrt
    side=128
    radius=2*side
    Q=10**10
    step=Q//side
    check(step*side==Q)
    unit=scale*100*Q*Q
    difference=[[[0]*27 for _ in range(2*radius+2)] for _ in range(2*radius+1)]
    price=[0]*9
    values=list(map(int,source("prices.txt",
        "f5b54971793f9e9eff4d0a7bcd947004dc7ee4c5bf38043a986f33b65fd68101").read_text().split()))
    check(len(values)==len(points)==8625)
    for (a,b,M),cost in zip(points,values):
        check(0<=cost<=1240000)
        x,y=int(a*Q),int(b*Q)
        check(x==a*Q and y==b*Q)
        if max(abs(x),abs(y))>2*Q:
            continue
        value=cost*(Q*Q//10000)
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
    L=F(".33")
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
    Z=[round(x*unit*25) for x in vec(H)]
    for row in difference:
        coeff=[0]*27
        for y,step_v in zip(range(-radius,radius+1),row):
            coeff=[x+y for x,y in zip(coeff,step_v)]
            dis=[Z[j]-67*(coeff[j]+y*(coeff[9+j]+y*coeff[18+j])) for j in range(9)]
            check(pos(dis))
    print("shared grid",2*radius+1,"radius x 1e6",int(r*10**6),flush=True)



def matrix():
    tb=run_path(str(old["source"]("phase-035-alphabet/checks/table.py",
        "5527c6f7361ef358bfcab4a421651f1150e622f4780b4419f0d4f5472d98a286")))
    raw,_=tb["setup"]()
    check(len(raw)==8626)
    _,cols,points=old["collect"](raw)
    joint(cols,raw[-1],points,F(".377"))

def lower(x):
    check(0<=x<=10)
    # Odd polynomial on x/8, then repeated squaring.
    v=F(1)
    for k in range(23,0,-1):
        v=1-v*x/(8*k)
    check(v>0)
    return F(int(v**8*10**12),10**12)


def main():
    n=27270000
    t,s,c,y,u=map(F,[".0001965",".000053",".0025",".753",".3958"])
    d=4*t*t
    a=(F(".377")/u)**2
    ks=[]
    total=0
    maxC=0
    for radius in map(F,[".3915",".39195",".3914"]):
        q=radius/u
        k=q*q
        ks.append(k)
        B,T=sharp(n,s*k,t*q,c)
        r=t*q/(low(s*k)-t*q)
        L=s/(d*(1+r))-3
        A=1+F(3,4)/L
        h=d*k*A
        check(k<F(".981") and F(".979")<A*k<F(".984"))
        check(r<F(".029") and h<F(".00000016"))
        C=(F(".294")*A/(24*L)+F(".179")*r*r/12)/(1-r*r)**2
        maxC=max(maxC,C)
        I3=h/low(c)**3+2*(1/low(c)-1/high(c+n*h))
        total+=B+C*I3
    check(T<F(".04125"))
    total/=3
    b=sum(ks)/3
    check(0<a<b<1)
    print("mean before space cost x 1e12 >=",int(total*10**12))
    cost=0
    left=0
    for end in map(F,[".004",".01",".02",".04",".09",".16",".25",".36",".64","1","1.5","2.2","5"]):
        right=min(n,int((end-c)/(F(".984")*d)))
        if right<=left:
            continue
        factor=F(1)
        if end<=F(".36"):
            z=F("1.74")*high(end)+end/2+F(".03")
            factor=min(factor,T/lower(z)/(1-high(F("1.02")*end)))
        factor=min(factor,F(".315")/lower(F(".52")*end))
        h=F(".979")*d
        v=c+left*h
        cost+=maxC*factor*F(".984")*d*(1/low(v)**3+
            2/h*(1/low(v)-1/high(c+right*h)))
        left=right
    check(left==n)
    print("discounted space cost x 1e12 <=",1+int(cost*10**12))
    gap=0
    stride=50000
    e=F(".055")
    for j in range(stride,16000001,stride):
        L=c+(n-j)*F(".979")*d
        H=c+(n-j+stride)*F(".984")*d
        M=(F(".981")*d*j+e*high(a*d*j/2))/(1-e*e)
        K=lower(H/2+y*y/(2*L))/high(2*F("3.142")*H)
        survival=lower((1+y/L)*M+M*M/(2*L))
        tail=6*(lower(2*L+F(".8"))+F("1e-11"))**2
        inc=stride*d*(b-a)*K*max(0,survival-tail)
        gap+=F(int(inc*10**15),10**15)
    print("shared credit x 1e12 >=",int(gap*10**12))
    print("mean x 1e12 >=",int((total-cost+gap)*10**12),"ceiling x 1e12 <=",1+int(T*10**12))
    check(total-cost+gap>T)
    print("excludes",n)
    print("PASS")


if __name__=="__main__":
    matrix()
    main()
