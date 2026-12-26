"""Rational lower bounds on overlap for adaptive binary experiments."""
from fractions import Fraction as F
from math import factorial, isqrt
from hashlib import sha256
from pathlib import Path
from runpy import run_path


def check(ok):
    if not ok:
        raise ArithmeticError("Bellman check failed")


SCALE = 10**16


def lowroot(x):
    # Nonnegative rational arguments only.
    return F(isqrt(int(x*SCALE**2)), SCALE)


def highroot(x):
    return lowroot(x)+F(1,SCALE)


def log_unit(x):
    check(1 <= x <= 2)
    y=(x-1)/(x+1)
    return 2*(sum(y**i/i for i in range(1,24,2))
              +y**25/(25*(1-y*y)))


def log_upper(x):
    count=0
    while x>2:
        x/=2
        count+=1
    return count*log_unit(F(2))+log_unit(x)


def gaussian_lower(v):
    # Use the order-16 exponential upper polynomial on the whole integral.
    area=highroot(v)*sum((-v/2)**j/((2*j+1)*factorial(j))
                         for j in range(17))
    return 1-F(".798")*area


def overlap(n,d,r,start=F(".02")):
    # d bounds conditional second moments, r bounds absolute half contrasts.
    check(isinstance(n,int) and n>=0)
    d,r,start=map(F,(d,r,start))
    check(0<r<1 and 0<d<1 and start>0)
    end=start+n*d
    a,b=lowroot(start),highroot(end)
    check(a>0)
    I1=d/a+2*(b-a)
    I2=d/start+log_upper(end/start)
    I3=d/a**3+2*(1/a-1/b)
    pi0,exp0=F("3.14159"),F("2.71828")
    check(2*pi0*F(".399")**2>1)
    check(18*pi0*exp0*F(".0807")**2>1)
    coeff=highroot(1/(1-r*r)**5)
    space=r*coeff*(F(".399")*r*I1+F(".0807")*I2)
    time=F(".1")*d*(I1+I3)
    return gaussian_lower(end)-space-time


def source(name, digest):
    base = Path(__file__).resolve().parent
    path = base / Path(name).name
    if not path.is_file():
        path = base.parent.parent / name
    check(sha256(path.read_bytes()).hexdigest() == digest)
    return path


def band(sp):
    # FCP1 mask. Each sum is a trace-corrected real QN1 slope.
    Q,pi,cis=sp["Q"],sp["PI"],sp["cis"]
    mask="00011111000011111100000011111110000000111111110000000001111111110000000001111111111000000000011111111111000000000001111111111100"
    check(len(mask)==128)
    means=[0,0,-3502086563,-1535671497,-762402883,-565366573]
    slopes=[0]*6
    for i in range(4096):
        if mask[i//32]=="1":
            u=Q//20+(2*i+1)*Q//4096
            a,b=2*pi*u//Q,32*isqrt(u*Q)
            amp=cis(pi*(u-21*Q//20)//(2*Q))[0]
            for j,angle in enumerate([a,-b,-a-b]):
                x,y=cis(angle)
                for k,z in enumerate([x,-y],2*j):
                    slopes[k]+=2*amp**2*(z-means[k]*Q//10**12)
    s=[F(2*v,4096*Q**3) for v in slopes]
    print("band slopes x 1e9",*[round(x*10**9) for x in s])
    err=F(40000,24*2048**2)+F("1e-9")
    check(s[4]-err>F(".63388"))
    check(s[4]+(2*s[2]-s[3])/25-err*F("1.12")>F(".6337"))
    for j,cap in enumerate(map(F,[".011",".011",".32"])):
        check(sum((abs(x)+err)**2 for x in s[2*j:2*j+2])<4*cap**2)


def distortion(bins):
    # Eight ordered centers. Floor weights, round scores, and cover their errors.
    W=[0]
    U=[0]
    V=[0]
    for z,w in sorted(bins.items()):
        if w:
            W.append(W[-1]+w)
            U.append(U[-1]+z*w)
            V.append(V[-1]+z*z*w)
    n=len(W)-1
    check(n>=8)
    def cost(i,j):
        return V[j]-V[i]-F((U[j]-U[i])**2,W[j]-W[i])
    prev=[0]+[cost(0,j) for j in range(1,n+1)]
    for k in range(2,9):
        out=[None]*(n+1)
        def solve(a,b,left,right):
            if a>b:
                return
            m=(a+b)//2
            val,i=min((prev[j]+cost(j,m),j) for j in range(left,min(m-1,right)+1))
            out[m]=val
            solve(a,m-1,left,i)
            solve(m+1,b,i,right)
        solve(k,n,k-1,n-1)
        prev=out
    loss=lowroot(prev[n]/(10**13*1024**2))-highroot(F(2))/2048
    check(loss>0)
    print("occupied bins",n,"distortion lower x 1e9",int(loss*loss*10**9))
    return loss*loss


def information(rows,f,tag,discrete):
    # Upper bound sum q^2/p via the variational formula, no division by true p.
    total=mass=0
    bins={}
    for i,row in enumerate(rows):
        p=row[0]+(1-f)*(row[1]+row[4])/2
        q={"band":row[7]+(2*row[5]-row[6])/25,"tx":row[7],"diag":row[1]-row[4]}[tag]
        check(p>0)
        h=round(q/p,10)
        total+=2*h*q-h*h*p
        mass+=p
        if discrete and i<len(rows)-1:
            z=round(1024*q/p)
            bins[z]=bins.get(z,0)+int(p*10**13)
    check(mass<2)
    L=F(2,1)/(1-f)*F("1.13") if tag!="diag" else F(2,1)/(1-f)
    coord={"band":F("1.12"),"tx":1,"diag":2}[tag]
    if discrete:
        total-=distortion(bins)
    return total+F("1e-19")+F("2.3e-9")*(2*L*coord+L*L*(2-f))


def test(label,rows,tag,f,s,t,n,pair=False):
    f,s,t,e=map(F,[f,s,t,".00005"])
    tau=e+s
    J=information(rows,f,tag,label=='eight-EP')
    if tag=="diag":
        target=F(".999")
        norm=F(2)
        sd=F(".04")+tau
    else:
        target=F(".6337") if tag=="band" else F(".63388")
        norm=F("2.27") if tag=="band" else F("2.02")
        sd=F(".08")*highroot(((1-f)*F(".32")**2+(1+f)*F(".011")**2)/F(".995"))+tau
    gap=F(".08")*target-norm*tau
    check(gap>0 and J>0)
    sigma=lowroot(gap*gap/J-sd*sd)
    drift=(t if pair else 2*t)+s
    print(label,"J upper x 1e9",1+int(J*10**9),"sigma lower x 1e9",int(sigma*10**9))
    check(2*t*sigma>e*(1+s))
    check(drift<F(".0005") and 4*t*t<s)
    m=0 if pair else t
    r=t/(lowroot(s)-m)
    d=4*t*t/(1-m*m/s)
    prob=overlap(n,d,r,".02")
    print("excluded",n,"drift x 1e9",int(drift*10**9),"overlap lower x 1e12",int(prob*10**12))
    check(prob>(F(".10") if pair else F(".075")))


def main():
    tb=run_path(str(source("phase-035-alphabet/checks/table.py",
        "5527c6f7361ef358bfcab4a421651f1150e622f4780b4419f0d4f5472d98a286")))
    sp=run_path(str(source("phase-035-alphabet/checks/spectra.py",
        "c1c4927f3943fab8715fc0ac09d34f55b1351b0a7a0c16b48d26a0ecafb46981")))
    path=source("phase-038-common-accuracy/experiments/common.txt",
        "3fd3115fd1ab1558ed09a32d07a47f982189efdcf8f6e3bd99ae801c51451223")
    table=[[F(int(x),10**12) for x in line.split()] for line in path.read_text().splitlines()[4:13]]
    raw,_=tb["setup"]()
    check(len(table)==9 and len(raw)==8626)
    band(sp)
    test("raw-EP",raw,"band",".88",".00008",".0002006",18200000)
    test("eight-EP",raw,"band",".88",".00009",".0001964",19100000)
    test("raw-TX",raw,"diag",".01",".00014",".000353",5000000,True)
    test("table-EP",table,"tx",".97",".0001",".0001374",40000000)
    test("table-TX",table,"diag",".75",".0001",".0001278",46400000)
    print("PASS")


if __name__=="__main__":
    main()
