"""Two marked faults on the LF4 response. No random sampling."""
from fractions import Fraction as F
from itertools import product
from hashlib import sha256
from pathlib import Path
from runpy import run_path
from math import isqrt
import ast

def check(ok):
    if not ok:
        raise ArithmeticError("flag test")

def source(name,digest):
    base=Path(__file__).resolve().parent
    p=base/Path(name).name
    if not p.is_file():
        p=base.parent.parent/name
    check(sha256(p.read_bytes()).hexdigest()==digest)
    return p

def inv(mat):
    n=len(mat)
    a=[list(r)+[F(i==j) for j in range(n)] for i,r in enumerate(mat)]
    for k in range(n):
        j=max(range(k,n),key=lambda i:abs(a[i][k]))
        a[j],a[k]=a[k],a[j]
        a[k]=[x/a[k][k] for x in a[k]]
        for i in range(n):
            if i!=k:
                a[i]=[x-a[i][k]*y for x,y in zip(a[i],a[k])]
    check(all(r[:n]==[int(i==j) for j in range(n)] for i,r in enumerate(a)))
    return [r[n:] for r in a]

def norm2(v):
    c=[v[i] for i in (1,2,4,5,6,7)]
    t=abs(v[0]+v[3])+sum(map(abs,c))/100
    return F(8,3)*F("1.005")**2*(t*t+v[0]**2+v[3]**2+2*sum(x*x for x in c))

def rank(rows,kind):
    K=inv(rows)
    sq=max(norm2([sum(a*b for a,b in zip(r,s)) for r in K])
           for s in product((-1,1),repeat=8))
    check(sq<332 and 332*(F(".00439")/F(".08")+F("8e-8"))**2<1)
    print(kind,"squared norm upper",1+int(sq))

def spatial(sp):
    Q=sp["Q"]
    waves=sp["fourier"](True)
    mu=[0,0,*[F(i,10**12) for i in (-7004173126,-3071342994,-1524805766,-1130733146)]]
    result=[]
    for blocks in (range(2,16,2),range(-14,0,2)):
        d=[F(0)]*9
        for k in blocks:
            for j,P in enumerate(sp["form"](waves[k])):
                d[j]+=sum(F(v,(i+1)*Q**2) for i,v in enumerate(P) if i%2==0)
        a,b,c,*u=[v*2*Q/(sp["KH"]-sp["KL"]) for v in d]
        u=[v-a*m for v,m in zip(u,mu)]
        result.append([round(y,9) for y in [b-a,*u[:2],c-a,*u[2:]]])
        print("X rows x 1e9",*[int(z*10**9) for z in result[-1]])
    return result


def bright_bound(row):
    # QN1 to U* M U. Test principal pivots of U*(M-.0101 I)U.
    a,b,x,y,c,h,k,z,t=row
    m,n,r,s=[F(i,10**12) for i in (-3502086563,1535671497,-762402883,565366573)]
    a-=F(".0101")
    V=[[a,x/2,h/2+m*a],[x/2,a+b,z/2+r*a],[h/2+m*a,z/2+r*a,a+c]]
    J=[[0,-y/2,-k/2+n*a],[y/2,0,-t/2+s*a],[k/2-n*a,t/2-s*a,0]]
    W=[v+[-q for q in j] for v,j in zip(V,J)]+[j+v for v,j in zip(V,J)]
    for i in range(6):
        W[i][i]-=F("1e-6")
    while W:
        p=W[0][0]
        check(p>0)
        W=[[v-x[0]*u/p for u,v in zip(W[0][1:],x[1:])] for x in W[1:]]

def tests():
    alpha,eta=map(F,(".00017",".00032"))
    check(alpha+eta+F("1e-7")<F(".0005"))
    check((1-alpha)*(1-eta)*(F(".0101")-F("1e-7"))>F(".01"))
    c=F(".000000243")
    check(c<alpha*F(".0086")/6)
    r=1-eta
    # c is subtracted from ordinary mass before multiplication by r.
    c*=r
    print("FI ratio ceilings x 1e9",*[1+int(v*10**9) for v in
            (eta/(eta+2*c),(1+eta/(eta+c))/2,eta/(eta+F(".02")))])
    check(r**7194>F(".1")>r**7195)
    n=7200
    fail=(r**n+n*(n-1)*c*eta*(r-2*c)**(n-2))/2
    check(fail>F(".05011"))
    print("free first count",7195,"common error at",n,"x 1e9 >=",int(fail*10**9))
    # Binary affinity at contamination .01. Round downward after each product.
    p=F(".01")
    h=1-2*p-eta+2*F(isqrt(int(p*(p+eta)*10**36)),10**18)
    n=329500
    x=F(1)
    for i in bin(2*n)[2:]:
        x=F(int(x*x*(h if i=="1" else 1)*10**18),10**18)
    check(x>F(".19"))
    print("fixed excludes",n,"affinity squared x 1e9 >=",int(x*10**9))
    print("PASS")

def main():
    e=source("phase-037-marginal-error/experiments/eight.txt","b5bbbd2779538d563e9a7ca221b402bb08bd7f135df5696d2b67fa01743733ba")
    rows=[[F(x)/10**9 for x in line.split()] for line in e.read_text().splitlines()[1:9]]
    sp=run_path(str(source("phase-035-alphabet/checks/spectra.py",
           "c1c4927f3943fab8715fc0ac09d34f55b1351b0a7a0c16b48d26a0ecafb46981")))
    rank(rows,"ET")
    rank(rows[:6]+spatial(sp),"PX")
    path=source("phase-038-common-accuracy/checks/common.py",
           "db1a87af31280d6101bdb6c3e968dfe96c1715b9c0553af22046377c14ce8ef3")
    table=ast.literal_eval(ast.parse(path.read_text()).body[7].value)
    check(len(table)==8625 and table[3449]=="1" and table[7412]=="5")
    tb=run_path(str(source("phase-035-alphabet/checks/table.py",
         "5527c6f7361ef358bfcab4a421651f1150e622f4780b4419f0d4f5472d98a286")))
    raw,_=tb["setup"]()
    weight=sum(3*raw[i][0]+raw[i][1]+raw[i][4] for i in (3449,7412))
    check(weight+5*F("2.3e-9")<F(".995e-7"))
    print("flag trace upper x 1e12",1+int((weight+5*F("2.3e-9"))/F(".995")*10**12))
    mat=source("phase-038-common-accuracy/experiments/common.txt",
         "3fd3115fd1ab1558ed09a32d07a47f982189efdcf8f6e3bd99ae801c51451223")
    A=[[F(n)/10**12 for n in line.split()] for line in mat.read_text().splitlines()[4:13]]
    q=[a[1]-a[5] for a in inv(A)]
    check(q[0]==0)
    z=q[1:]
    print("inverse combination",1+int(sum(map(abs,z))),"norm2",1+int(norm2(z)))
    check(sum(map(abs,z))<34 and norm2(z)<27**2)
    for i in (4,6):
        gap=abs(sum(x*y for x,y in zip(z,rows[i])))*F(".08")
        check(gap>F(".354") and (gap-27*F(".00055")-F("1e-6"))*F(".00032")>F(".0001"))
        print("word contrast at",i,"x 1e9",int(gap*10**9))
    for j in (1,5):
        bright_bound(A[j])
    tests()

if __name__=="__main__":
    main()
