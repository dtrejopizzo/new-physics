"""Positivity obstruction to a signed minimum on overlapping band events."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from runpy import run_path


def check(ok):
    if not ok:
        raise ArithmeticError("common score certificate")


def source(name, digest):
    base = Path(__file__).resolve().parent
    path = base / Path(name).name
    if not path.is_file():
        path = base.parent.parent / name
    check(sha256(path.read_bytes()).hexdigest() == digest)
    return path


def inverse(A):
    n=len(A)
    T=[row+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        k=max(range(j,n),key=lambda i:abs(T[i][j]))
        T[k],T[j]=T[j],T[k]
        T[j]=[a/T[j][j] for a in T[j]]
        for i in range(n):
            if i!=j:
                T[i]=[a-T[i][j]*b for a,b in zip(T[i],T[j])]
    check(all(r[:n]==[int(i==j) for i in range(n)] for j,r in enumerate(T)))
    return [r[n:] for r in T]


def positive(A):
    check(A==list(map(list,zip(*A))))
    while A:
        x=A[0][0]
        check(x>0)
        A=[[a-r[0]*w/x for a,w in zip(r[1:],A[0][1:])] for r in A[1:]]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def mv(A,v):
    return [dot(a,v) for a in A]


def sq(v):
    return dot(v,v)


def signs(v,bound):
    # Use the coefficient matrix in QN1 and the printed physical overlaps.
    a,x,y,b,s,t,h,k=v
    g,j,w,r=map(F,["-.003502086563",".001535671497","-.000762402883",".000565366573"])
    c=-a-b-2*(g*s-j*t+w*h-r*k)
    re=[[c,x,s],[x,a,h],[s,h,b]]
    im=[[0,-y,-t],[y,0,-k],[t,k,0]]
    A=[p+[-z for z in q] for p,q in zip(re,im)]+[q+p for p,q in zip(re,im)]
    for z in (-1,1):
        positive([[int(i==j)*(F(bound,2)/F("1.005")-F("1e-6"))+z*r
                   for j,r in enumerate(row)] for i,row in enumerate(A)])


masks=["1100001111000011","0000111100001111","0010100100110011",
       "0110010110011001","1001010101001011","0011010110101101"]


def nominal(raw,w):
    # Round h to 1e-8. Accumulate the two score Grams using integer products.
    K=[[0]*8 for _ in range(8)]
    for i,row in enumerate(raw):
        p=row[0]+(1-w)*(row[1]+row[4])/2
        check(p>0)
        h=[round(z*10**8/p) for z in row[1:]]
        check(max(map(abs,h))<23*10**8)
        mass=round(p*10**18)
        for j in range(8):
            for k in range(j+1):
                K[j][k]+=mass*h[j]*h[k]
        if i==5982:
            ph=p
            cell=[F(x,10**8) for x in h]
    J=[[F(K[max(i,j)][min(i,j)],10**34) for j in range(8)] for i in range(8)]
    positive([[z-int(i==j)*F(".32") for i,z in enumerate(r)] for j,r in enumerate(J)])
    delta=F("2.3e-9")
    rem=8*(505+23)*(delta*(1+2*23)+F("1e-8"))
    err=8*(2*23+2*23**2)*delta+F("1e-8")+rem
    check(err<F(".0006"))
    check(ph-2*delta>F(".85e-6"))
    check(sq(cell)<33**2 and (3+2*33)*delta/(ph-2*delta)+F("1e-7")<F(".19"))
    return ph,cell,inverse(J),p


def witness(raw,sp,rows,W,exact):
    ell=([1,1,1,0,-2,1] if exact else [1,0,1,0,-1,0])+[0,0]
    w=F(".01") if exact else F(".002")
    a=2 if exact else 1
    target=[F(".08")*dot(ell,t) for t in zip(*rows)]
    alpha=mv(W,raw[-1][1:])
    lam=F("16.28") if exact else F("17.16")
    tol=F(0) if exact else F(".00005")
    nn=max(sum(map(abs,t)) for t in zip(*W))
    check(sum(map(abs,alpha))+nn*8*(F("2.3e-9")+lam*(F("8e-10")+F("2.02")*tol))<lam)
    margin=F(".0006")
    for i,t in enumerate([42,42,49,66,54,81]):
        if ell[i]:
            signs(W[i],t)
            z=sum(map(abs,W[i]))*(F("2.3e-9")+lam*F("8e-10"))+lam*t*tol
            check((alpha[i] if ell[i]>0 else -alpha[i])>z+margin)
    values=[dot(ell,list(map(int,u))) for u in zip(*masks)]
    check(max(values)==a and min(values)==-1)
    Q,pi,cis=(sp[k] for k in ("Q","PI","cis"))
    def integral(n):
        x=Q//20+Q*n//8
        return F(x,2*Q)+F(cis(pi*(x-21*Q//20)//Q)[1],2*pi)
    mass=sum(x*(integral(i+1)-integral(i)) for i,x in enumerate(values))
    mean=mass-F("1e-8")-a*F(".0051")-2*a*tol
    ph,h,B,pr=nominal(raw,w)
    t=mv(B,h)
    r=raw[-1][1:]
    b=-pr-dot(t,r)
    det=dot(t,target)
    check(sq(t)<F("9.3")**2)
    check(sq(mv(B,r))<F(".21")**2)
    check(sq(mv(B,target))<(F(".22") if exact else F(".14"))**2)
    check(F("9.3")+(F(".19")+F("9.3")*F(".0006"))/F(".3194")<10)
    scale=F(".19")+10*F(".0006")
    bl=b-scale*F(".21")-F("1e-6")
    db=(F(".22") if exact else F(".14"))*scale
    db+=10*3*(F("2.02")*2*a*tol+3*a*F("8e-10"))
    check(bl>0)
    lower=mean+det-db+3*a*bl/lam
    print("w x 1e3",int(w*1000),"cell p x 1e12",round(ph*10**12),
          "signed combination lower x 1e6",int(lower*10**6),"ceiling",a)
    check(lower>a+F(".02"))
    extra=F(".85e-6")*margin*(F(".02")/(3*a))**2/lam
    print("excess beyond signed x 1e18",int(extra*10**18))
    check(extra>F("1e-16"))


def event(sp):
    Q=sp["Q"]
    waves=sp["fourier"](True)
    d=[0]*9
    for k in range(2,16,2):
        for j,P in enumerate(sp["form"](waves[k])):
            d[j]+=sum(F(v,(i+1)*Q**2) for i,v in enumerate(P) if i%2==0)
    x=sp["KH"]-sp["KL"]
    a,b,c,*u=[v*2*Q/x for v in d]
    mu=[0,0,*[F(i,10**12) for i in [-7004173126,-3071342994,-1524805766,-1130733146]]]
    u=[v-a*m for v,m in zip(u,mu)]
    result=[round(y,9) for y in [b-a,*u[:2],c-a,*u[2:]]]
    print("X slope x 1e9",*[int(x*10**9) for x in result])
    return result


def main():
    tb=run_path(str(source("phase-035-alphabet/checks/table.py",
        "5527c6f7361ef358bfcab4a421651f1150e622f4780b4419f0d4f5472d98a286")))
    sp=run_path(str(source("phase-035-alphabet/checks/spectra.py",
        "c1c4927f3943fab8715fc0ac09d34f55b1351b0a7a0c16b48d26a0ecafb46981")))
    path=source("phase-037-marginal-error/experiments/eight.txt",
        "b5bbbd2779538d563e9a7ca221b402bb08bd7f135df5696d2b67fa01743733ba")
    raw,_=tb["setup"]()
    check(len(raw)==8626)
    rows=[[F(int(z),10**9) for z in s.split()] for s in path.read_text().splitlines()[1:8]]
    rows.append(event(sp))
    W=inverse([[F(".08")*x for x in row] for row in zip(*rows)])
    for exact in [True,False]:
        witness(raw,sp,rows,W,exact)
    print("PASS")


if __name__=="__main__":
    main()
