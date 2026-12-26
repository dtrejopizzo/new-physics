"""Simultaneous positive laws on a fixed raw detector. No random draws."""
from math import isqrt
from itertools import product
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


S=10**11
DELTA=F("2.3e-9")
TOL=F(".00013")
E=F(".00005")
X=[-40207056,5437163,1695360,959287761,-7258986,3054298,-714850,-412106]


def norm(v):
    return F(isqrt(int(sq(v)*10**24))+1,10**12)


def row(a,b,c,t):
    mu=[F(i,10**12) for i in [0,0,-7004173126,-3071342994,-1524805766,-1130733146]]
    v=[x-a*m for x,m in zip(t,mu)]
    return [round(S*x) for x in (a,b,c,b-a,*v[:2],c-a,*v[2:])]


def bins(sp):
    q,pi,cis=(sp[k] for k in ("Q","PI","cis"))
    weights=sp["weights"](32)
    weights[0]/=2
    weights.append(weights[0])
    check(weights==weights[::-1] and sum(weights)==1)
    weights=[int(q*x) for x in weights]
    aux=[0]*128
    energy=[[0]*6 for _ in aux]
    for i in range(256):
        for j in range(33):
            u=q//20+q*(32*i+j)//4096
            mass=weights[j]*cis(pi*(u-21*q//20)//(2*q))[0]**2
            aux[i//2]+=mass
            t,x=2*pi*u//q,-32*isqrt(u*q)
            for k,phase in enumerate((t,x,x-t)):
                c,s=cis(phase)
                energy[i//2][2*k]+=2*mass*c
                energy[i//2][2*k+1]-=2*mass*s
    result=[]
    for a,v in zip(aux,energy):
        x=F(a,128*q**3)
        result.append(row(x,x,x,[F(b,128*q**4) for b in v]))
    check(abs(sum(v[0] for v in result)-S)<128)
    data=[result]
    for space in [False,True]:
        waves=sp["fourier"](space)
        width=sp["KH"]-sp["KL"] if space else 2*q
        a0=[]
        for k in range(-24,26,2):
            f=[sum(F(v,(i+1)*q**2) for i,v in enumerate(poly) if i%2==0)
               for poly in sp["form"](waves[k])]
            a,b,c,*v=[z*2*q/width for z in f]
            a0.append(row(a,b,c,v))
        data.append(a0)
    check(max(abs(sum(v for v in col)-x*100) for col,x in
              zip(zip(*(z[3:] for z in data[2][13:20])),X))<110)
    return data


def gram(raw,w):
    mat=[[0]*8 for _ in range(8)]
    cells=[]
    L=int(2/(1-w))+2
    check(L>=2/(1-w)+1)
    for x in raw:
        prob=x[0]+(1-w)*(x[1]+x[4])/2
        check(prob>0)
        h=[round(z*S/prob) for z in x[1:]]
        check(max(map(abs,h))<S*L)
        p=round(prob*10**20)
        cells.append((p,h))
        for j in range(8):
            for k in range(j+1):
                mat[j][k]+=p*h[j]*h[k]
    K=[[F(mat[max(i,j)][min(i,j)],10**20*S*S) for j in range(8)] for i in range(8)]
    err=8*DELTA*(2*L+(2-w)*L**2)+F("1e-7")
    check(err<F(".001") and 8*(3*L/S+F(len(cells)*L*L,10**20))<F("1e-7"))
    positive([[z-int(i==j)*F(".15") for i,z in enumerate(r)] for j,r in enumerate(K)])
    return cells,K,err


def signed(K,err,raw,pr,B):
    r=raw[-1][1:]
    W=inverse([[z+int(i==j)*err for i,z in enumerate(t)] for j,t in enumerate(K)])
    x=mv(W,r)
    check(sum(map(abs,x))<2)
    eta=pr*(1-pr)-dot(r,x)+F("2e-8")
    alpha=mv(B,r)
    lam=(sum(map(abs,alpha))-64*8*DELTA)/(1+64*8*(F("2.02")*TOL+F("1e-9")))
    check(eta>0 and lam>14)
    return eta/lam**2


def budget(K,err,Y,price):
    # Variance term of the intrinsic noise, with a conservative uniform
    # spectral perturbation bound. Return the squared-price certificate.
    W=inverse([[z+int(i==j)*err for i,z in enumerate(t)] for j,t in enumerate(K)])
    floors=[]
    for y in zip(*Y):
        v=dot(y,mv(W,y))
        ydev=F(".000264")
        check(F("2.02")*TOL+F("1e-9")<ydev)
        dev=norm([ydev]*8)/F(".38")
        check(F(".38")**2<F(".15"))
        check(v>dev**2)
        floors.append((F(isqrt(int(v*10**24)),10**12)-dev)**2)
    floor=price+sum(floors)/8-(F(".04")+TOL)**2
    print("variance floors x 1e9",*[int(10**9*x) for x in floors])
    print("mean square lower x 1e12",int(floor*10**12))
    return floor


def integrated(w,events,raw,Y,B):
    print("probe percent",int(100*w))
    cells,K,err=gram(raw,w)
    inv=inverse(K)
    # Rounding the inverse entries first bounds the denominator size.
    W=[[round(t*10**15) for t in row] for row in inv]
    pr=F(cells[-1][0],10**20)
    bound=signed(K,err,raw,pr,B)
    print("Gram guard x 1e12",1+int(err*10**12),
          "signed upper x 1e12",1+int(bound*10**12))
    lists=[]
    for lst in events:
        lines=[]
        for a,b,c,*y in lst:
            m=F(23,75)*(a+b+c)+F(2,25)*(w*a+(1-w)*(b+c)/2)
            lines.append((round(m),a+b+c,[round(z*F(2,25)) for z in y]))
        lists.append(lines)
    costs=[0]*5
    counts=[0]*5
    masses=[0]*5
    winners=[0]*8
    A=[[round(x*S) for x in t] for t in B]
    for mass,h in cells:
        plow=F(mass,10**20)-(2-w)*DELTA-F("1e-20")
        if plow<=0:
            continue
        z=[round(F(v,10**15)) for v in mv(W,h)]
        # v is an enclosure center for J^{-1} h_i.
        v=[F(t,S) for t in z]
        gap=F("1e-9")+(err*(norm(v)+F("1e-9"))+
             (3*DELTA+((2-w)*DELTA)*(norm([F(t,S) for t in h])+F("1e-9")))/plow
             +F("1e-10"))/F(".149")
        fees=[]
        cuts=[]
        for blocks in lists:
            M=total=0
            g=[0]*8
            for m,tr,y in blocks:
                if m*S+dot(y,z)<0:
                    M+=m
                    total+=tr
                    g=[t+x for t,x in zip(g,y)]
            fee=0
            if any(g):
                # Only nonempty, negative unions can contribute.
                dev=F(".000102")
                mtop=F(M,S)+E+F(".0051")*abs(total)/(3*S)+F("1e-7")
                loss=dev*sum(map(abs,v))+gap*(norm([F(t,S) for t in g])+3*dev)
                deficit=-mtop-F(dot(g,z),S*S)-loss
                if deficit>0:
                    coeff=[F(t,S*S) for t in mv(A,g)]
                    check(sum(map(abs,g))<2*S)
                    hi=sum(map(abs,coeff))+F("1e-8")
                    d=F(".000264")
                    rad=94*(dev+d*hi)/(1-3*94*d)
                    length=norm(coeff)+F("1e-8")+rad
                    fee=int(plow*(deficit/length)**2*10**22)
                    cuts.append((1<<len(fees),int(deficit*10**10/length**2),
                                 deficit,coeff,F("1e-8")+rad))
            fees.append(fee)
        best=max(fees)
        label=1<<fees.index(best)
        fees.append(best)
        if len(cuts)>1:
            for k in (3,5,6,7):
                use=[t for t in cuts if t[0]&k]
                if len(use)<2 or sum(t[0] for t in use)!=k or min(t[1] for t in use)==0:
                    continue
                gain=sum(t[1]*t[2] for t in use)
                penalty=sum(t[1]*t[4] for t in use)
                direction=[sum(t[1]*t[3][j] for t in use) for j in range(8)]
                fee=int(plow*(gain/(norm(direction)+penalty))**2*10**22)
                if fee>best:
                    label,best=k,fee
        if best:
            winners[label]+=1
        fees.append(best)
        for j,x in enumerate(fees):
            if x:
                counts[j]+=1
                masses[j]+=int(plow*10**20)
                costs[j]+=x
    for j,tag in enumerate(("E","T","X","max","joint")):
        print(tag,"cells",counts[j],"mass lower x 1e9",masses[j]//10**11,
              "sum lower x 1e12",costs[j]//10**10)
    price=F(costs[-1],8*10**22)
    print("winning cells",*winners[1:],"price lower x 1e12",int(price*10**12),
          "factor over signed",int(price/bound))
    floor=budget(K,err,Y,price)
    if w==F(".88"):
        check(price>F(".00005076") and bound<F(".00000954"))
        s=F(".00004")
        t=F(".00045725")
        threshold=(E*(1+s)/(2*t))**2
        previous=floor-price+F(costs[-2],8*10**22)
        check(t+s<F(".0005") and E+s<=TOL and previous<threshold<floor)
        pack=run_path(str(source("phase-039-training-cost/checks/packing.py",
            "045bb8ead41dd3c8a726b6d19bd4fd48b595d3cc513b8a35219289ba2a183ddd")))
        lo,limit=pack["sharp"](3100000,s,t,".012","0",1,True)
        check(lo>limit)
        print("separation x 1e12",int(previous*10**12),int(threshold*10**12),
              "excludes",3100000,"overlap lower x 1e12",int(lo*10**12))
    else:
        check(price>F(".00012625") and bound<F(".00000007024"))
    return floor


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
    rows.append([F(z,10**9) for z in X])
    Y=[[F(".08")*x for x in row] for row in zip(*rows)]
    B=inverse(Y)
    check(max(sum(map(abs,t)) for t in zip(*B))<64)
    check(max(sq(mv(B,s)) for s in product([-1,1],repeat=8))<94**2)
    events=bins(sp)
    for w in [F(".88"),F(".99")]:
        floor=integrated(w,events,raw,Y,B)
        check(floor>0)
    print("PASS")


if __name__=="__main__":
    main()

