"""Uniform compression loss. Run with the reviewed FCN2 and FCH1 checks."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from runpy import run_path


def check(ok):
    if not ok:
        raise ArithmeticError("compression bound")


def source(name,digest):
    base=Path(__file__).resolve().parent
    path=base / Path(name).name
    if not path.is_file():
        path=base.parent.parent / name
    check(sha256(path.read_bytes()).hexdigest()==digest)
    return path


fc=run_path(str(source("phase-039-training-cost/checks/coherent.py",
    "2d861cc18bf5e87af18d0b997692872f3f3c867d2f69550f8215dcc4318871b7")))
G,dirs,forms,mul,positive,block,sharp=[fc[k] for k in ("G","dirs","forms","mul","positive","block","sharp")]
unit=10**18
bins=50


def matrix(v):
    a,b,c,x,y,z,t,h,k=v
    return ([[a,x,z],[x,b,h],[z,h,c]],
            [[0,y,t],[-y,0,k],[-t,-k,0]])


def pivot(cost):
    # Real and imaginary parts of a Hermitian 6x6 matrix with f last.
    (a,b),(c,d),(e,f)=[matrix(cost[i:i+9]) for i in (0,9,18)]
    order=(0,1,2,4,5,3)
    def join(A,B,C):
        H=[x+y for x,y in zip(A+B,B+C)]
        return [[H[i][j] for j in order] for i in order]
    X,Y=join(a,c,e),join(b,d,f)
    prev=1
    for k in range(5):
        t=X[k][k]
        if t<=0:
            return 0
        for i in range(k+1,6):
            r,s=X[i][k],Y[i][k]
            for j in range(k+1,i+1):
                u,v=X[j][k],Y[j][k]
                X[i][j],a0=divmod(t*X[i][j]-r*u-s*v,prev)
                Y[i][j],b0=divmod(t*Y[i][j]-s*u+r*v,prev)
                check(a0==b0==0)
        prev=t
    return max(0,X[5][5]//prev)


def price(hist):
    # Discard the first bin in each consecutive block.
    n=len(hist)
    table=[]
    for j in range(n):
        row=[0]*(j+1)
        z=[0]*27
        for i in range(j-1,-1,-1):
            z=[x+y for x,y in zip(z,hist[i+1])]
            row[i]=pivot(z)
        table.append(row)
    prev=[0]+[2*unit]*n
    for _ in range(8):
        prev=[0]+[min(prev[i]+x for i,x in enumerate(row)) for row in table]
    return F(prev[n],unit)


def histograms(raw):
    hist=[{} for _ in range(3)]
    columns=[[0]*9 for _ in range(5)]
    for i,row in enumerate(raw):
        p=sum(x*y for x,y in zip(fc["d"],row))/fc["tr"]
        check(p>0)
        a,b=[round(sum(x*y for x,y in zip(v,row[1:]))/p,10) for v in fc["L"]]
        check(a*a+b*b<49)
        ar=[round(unit*x) for x in forms(row)]
        for r,h in enumerate((a,b,a*a,2*a*b,b*b)):
            for k,z in enumerate(ar):
                columns[r][k]+=round(h*z)
        if i==len(raw)-1:
            continue
        for j,(x,y) in enumerate(dirs[::2]):
            h=x*a+y*b
            if abs(h)<=2:
                v=hist[j].setdefault(round(h*bins),[0]*27)
                for k,z in enumerate(ar):
                    v[k]+=z
                    v[k+9]+=round(h*z)
                    v[k+18]+=round(h*h*z)
    return [[v[i] for i in sorted(v)] for v in hist],[[F(x,unit) for x in r] for r in columns]


def bright(raw):
    q=block(forms(raw[-1]))
    X=[[G[i][0]*G[0][j]+G[i][3]*G[3][j] for j in range(6)] for i in range(6)]
    positive([[q[i][j]+F(".57")*X[i][j]-F(".55")*G[i][j]-F(".00001")*int(i==j)
               for j in range(6)] for i in range(6)])


def upper(j,cols,cost,r):
    x,y=dirs[2*j]
    a,b,c,d,g=cols
    C=block([x*u+y*v for u,v in zip(a,b)])
    B=block([x*x*u+x*y*v+y*y*z for u,v,z in zip(c,d,g)])
    P=mul(C,C)
    l=F(".55")
    v=(1-F(".45")*(1/l-1))/F("1.005")
    positive([[r*r*G[i][k]-B[i][k]+v*P[i][k]+(1-l)*cost*int(i==k and i%3==0)
               -F(".00002")*int(i==k) for k in range(6)] for i in range(6)])


def main():
    tb=run_path(str(source("phase-035-alphabet/checks/table.py",
        "5527c6f7361ef358bfcab4a421651f1150e622f4780b4419f0d4f5472d98a286")))
    raw,_=tb["setup"]()
    check(len(raw)==8626)
    bright(raw)
    hist,cols=histograms(raw)
    bounds=list(map(F,[".3936",".3940",".3937"]))
    for j,target in enumerate(bounds):
        cost=price(hist[j])
        print("angle",60*j,"bins",len(hist[j]),"price x 1e9 >=",int(cost*10**9),flush=True)
        upper(j,cols,cost,target)
    total=0
    n=26300000
    for target in bounds:
        rat=target/F(".3958")
        B,T=sharp(n,F(".000053")*rat**2,F(".0001965")*rat)
        print("ratio x 1e9 <=",1+int(rat*10**9),"overlap x 1e12 >=",int(B*10**12))
        total+=B
    print("excludes",n,"average x 1e12 >=",int(total*10**12/3),"ceiling x 1e12 <=",1+int(T*10**12))
    check(total>3*T)
    print("PASS")


if __name__=='__main__':
    main()
