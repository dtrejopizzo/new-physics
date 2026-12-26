"""Common response constraints and the dedicated rejection. No draws."""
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


def residual(raw):
    # Gram of a variational approximation to the eight raw scores.
    K=[[0]*8 for _ in range(8)]
    for row in raw:
        p=row[0]+F(".495")*(row[1]+row[4])
        q=row[1:]
        check(p>0)
        h=[round(z/p,8) for z in q]
        check(max(map(abs,h))<21)
        for i in range(8):
            for j in range(i+1):
                K[i][j]+=q[i]*h[j]+q[j]*h[i]-p*h[i]*h[j]
    J=[[K[max(i,j)][min(i,j)] for j in range(8)] for i in range(8)]
    delta=F(".00005")
    check(9*(42+441*2)*F("2.3e-9")<delta)
    aug=[row+[z] for row,z in zip(J,q)]+[q+[p*(1-p)]]
    def test(shift,last):
        return [[v+shift-int(i==j==8)*last if i==j else v
                 for j,v in enumerate(r)] for i,r in enumerate(aug)]
    lo=F(".136")
    positive(test(-delta,lo))
    print("rejection probability x 1e12",round(p*10**12))
    print("residual squared lower x 1e9",int(lo*10**9))
    return q,lo,[[round(x,9) for x in row] for row in J]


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
    q,lo,J=residual(raw)
    rows=[[F(int(z),10**9) for z in s.split()] for s in path.read_text().splitlines()[1:8]]
    rows.append(event(sp))
    K=inverse([[F(".08")*x for x in row] for row in zip(*rows)])
    norm=max(sum(map(abs,row)) for row in zip(*K))
    alpha=[sum(x*y for x,y in zip(row,q)) for row in K]
    print("inverse 1-norm upper x 1e6",1+int(norm*10**6))
    print("nominal coefficients x 1e6",*[round(x*10**6) for x in alpha])
    for name,e in [("exact",F(0)),("calibrated",F(".00005"))]:
        shrink=8*norm*(F("2.02")*e+F(".08")*F("1e-8"))
        check(shrink<1)
        bound=(sum(map(abs,alpha))+8*norm*F("2.3e-9"))/(1-shrink)
        check(lo/bound**2>F(".00046195"))
        print(name,"l1 upper x 1e6",1+int(bound*10**6),
              "excess lower x 1e12",int(lo*10**12/bound**2))
    # A lower benchmark for an observable word-variance test at nominal M.
    delta=F(".0005")
    check(8*(2*101+2*101**2)*F("2.3e-9")+F("1e-8")<delta)
    U=[[v+int(i==j)*delta for j,v in enumerate(row)] for i,row in enumerate(J)]
    positive([[v-F(".32")*int(i==j) for j,v in enumerate(row)] for i,row in enumerate(U)])
    inv=inverse(U)
    baselines=[]
    for row in rows:
        y=[F(".08")*x for x in row]
        v=sum(y[i]*inv[i][j]*y[j] for i in range(8) for j in range(8))
        check(F(".001")<v<F(".0074"))
        baselines.append(int(v*10**6))
    print("variance benchmarks x 1e6",*baselines)
    check(8*(F("2.02")*F(".00005")+F(".08")*F("1e-8"))**2<F(".32")*F(".00051")**2)
    check(F(".087")**2>F(".0074"))
    check(F(".00046195")-2*F(".00051")*F(".087")>F(".00037"))
    check(8*10000000*F(".00025")**2==5)
    print("validation pairs",10000000,"excess x 1e6 >",370)
    print("PASS")


if __name__=="__main__":
    main()
