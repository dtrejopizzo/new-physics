"""Generate edge-zero packet matrices and check a free code and chart localization."""
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path
from hashlib import sha256
from math import lcm
import subprocess
from tempfile import TemporaryDirectory

def check(ok):
    if not ok:
        raise ArithmeticError("edge-zero region")

def load():
    f=Path(__file__).resolve().with_name("coherent.py")
    if not f.is_file():
        f=Path("checks/coherent.py")
    check(sha256(f.read_bytes()).hexdigest()=="2d861cc18bf5e87af18d0b997692872f3f3c867d2f69550f8215dcc4318871b7")
    return run_path(str(f))

fc=load()
block,mul,positive,G=(fc[k] for k in ("block","mul","positive","G"))
unit=10**17
scale=10**19
den=10**10
u,s,last=map(F,(".3958",".000053",".000786"))
cap=F(".956")
centers=list(map(F,"-2.64213 -1.38268 -.72949 -.22652 .28054 .71778 1.42027 2.56296".split()))
probe=[100000000,2664286,8290700,0,-6181602,-2400727]

def transpose(A):
    return list(map(list,zip(*A)))

def unpack(A):
    # Top left real, bottom left imaginary. Complex upper triangle.
    return [A[i][i] for i in range(3)]+[A[i+d][j] for i,j in ((0,1),(0,2),(1,2)) for d in (0,3)]

def inverse(A):
    eye=[[F(i==j) for j in range(6)] for i in range(6)]
    T=[list(map(F,row))+b for row,b in zip(A,eye)]
    for j in range(6):
        T[j]=[z/T[j][j] for z in T[j]]
        for i in range(6):
            if j!=i:
                T[i]=[x-T[i][j]*y for x,y in zip(T[i],T[j])]
    out=[r[6:] for r in T]
    check(mul(A,out)==eye)
    return out

def rawrows():
    setup=run_path(str(fc["source"]("phase-035-alphabet/checks/table.py",
        "5527c6f7361ef358bfcab4a421651f1150e622f4780b4419f0d4f5472d98a286")))["setup"]
    rows,m=setup()
    check(len(rows)==8626 and all(abs(a-b)<=F("5e-13") for a,b in zip(m,fc["m"])))
    for row in rows:
        p=sum(x*y for x,y in zip(fc["d"],row))/fc["tr"]
        check(p>0)
        r=[sum(x*y for x,y in zip(v,row[1:])) for v in fc["L"]]
        a,b=[round(x*den/p) for x in r]
        check(a*a+b*b<49*den**2)
        tx=row[1]-F("1.098")*row[4]-F(".04")*row[0]
        yield [round(x*scale) for x in fc["forms"](row)],a,b,round(r[1]*unit),(round(tx*unit),round((tx+F(".04")*row[0]-row[2])*unit),round((tx-F(".095")*row[0])*unit))

def family():
    rows=list(rawrows())
    inv=inverse(G)
    Y=[]
    for k in (1,2):
        C=block([F(sum(row[k]*row[0][j] for row in rows),scale*den) for j in range(9)])
        Y.append(mul(inv,C))
    L=lcm(den,*(z.denominator for A in Y for row in A for z in row))
    Y=[[[int(v*L) for v in row] for row in A] for A in Y]
    f=F(1,scale*2*L)/u
    g=F(1,scale*L**2)/u**2
    # Maintain a common integer denominator through both endpoint shifts.
    factors=[F(1,scale),f,g*s,last*f,g,g/(1-last**2/(4*s))]
    d=lcm(*(z.denominator for z in factors))
    fa,fh,fd,fx,fb,ft=[int(z*d) for z in factors]
    out=[[],[]]
    tx=[]
    total=[0]*9
    def rnd(z):
        return (2*z*unit+d)//(2*d)
    for row,a,b,y,t in rows:
        A=block(row)
        ds=[]
        for Yk,h in zip(Y,(a,b)):
            B=[[(h*(L//den) if i==j else 0)-z for j,z in enumerate(r)] for i,r in enumerate(Yk)]
            R=mul(A,B)
            if not ds:
                H=unpack([[x+y for x,y in zip(r,w)] for r,w in zip(R,transpose(R))])
            ds.append(unpack(mul(transpose(B),R)))
        D=[x+y for x,y in zip(*ds)]
        total=[x+y for x,y in zip(total,D)]
        base=[fa*x+fd*z for x,z in zip(row,D)]
        slope=[rnd(fh*z) for z in H]
        tx.append(t)
        for target,k,m in zip(out,(0,fx),(fb,ft)):
            target.append(([rnd(x+k*z) for x,z in zip(base,H)],slope,[rnd(m*z) for z in ds[0]],y))
    Q=[round((v+F(fd*z,d))*unit) for v,z in zip(unpack(G),total)]
    return Q,out,tx,[a for _,a,b,y,z in rows]

def mat(v):
    return block([F(x,unit) for x in v])

def rejection(rows):
    e,h,b,y=rows[-1]
    A=mat(e)
    X=mat(h)
    for i in (1,4):
        X[i][i+1]+=F(".105")
        X[i+1][i]-=F(".105")
    guard=F("4e-8")
    for j in range(6):
        A[j][j]-=guard
    positive(A)
    C=mul(transpose(X),mul(inverse(A),X))
    for j in range(6):
        C[j][j]+=guard+F("1e-14")
    b[:]=[round(v*unit) for v in unpack(C)]
    B=mat(b)
    for j in range(6):
        B[j][j]-=guard
    positive([a+x for a,x in zip(A,X)]+[x+z for x,z in zip(transpose(X),B)])

def chart(Q,rows):
    rejection(rows)
    B=[sum(col) for col in zip(*(r[2] for r in rows))]
    target=list(map(F,".06 -.16 -.0097 0 0 0 0 0 0".split()))
    positive(block([z+(cap*q-b)/unit-F(".0002")*(i<3) for i,(z,q,b) in enumerate(zip(target,Q,B))]))
    for i in range(9):
        check(abs(sum(r[0][i] for r in rows)-Q[i])<10000)
        check(abs(sum(r[1][i] for r in rows))<10000)
    print("chart slack > .0002")

def quadratic(v):
    return sum(u*a*b for a,r in zip(probe,block(v)) for u,b in zip(r,probe))

def witness(Q,out,tx):
    n=quadratic(Q)
    q=[quadratic(row[0]) for row in out[0]]
    w=[quadratic(row[0]) for row in out[1]]
    g=[quadratic(row[1]) for row in out[0]]
    check(min(q+w)>0 and n>0)
    y=[r[-1] for r in out[0]]
    center=[int(z*10**5) for z in centers]
    def codes(m):
        return [min(range(8),key=lambda i:abs(a*center[i]-2*b*10**5)) for a,b in zip(m[:-1],g[:-1])]+[8]
    mid=[a+b for a,b in zip(q,w)]
    for label,m in (("mid",mid),("left",[2*a for a in q]),("right",[2*a for a in w])):
        code=codes(m)
        def pool(x):
            t=[0]*9
            for i,v in zip(code,x):
                t[i]+=v
            return t
        G=pool(g)
        z=[F(2*a,b) for a,b in zip(G,pool(mid))]
        check(max(map(abs,z))<3)
        if label=="mid":
            pi=[F(a,2*n) for a in pool(mid)]
            check(min(pi)>F(".006") and min(pi[2],pi[5])>F(".175"))
            check(max(map(abs,z))<F("2.7"))
            check(F("-.739")<z[2]<F("-.721") and F(".711")<z[5]<F(".729"))
            print("midpoint mass x 1e6",*[int(a*10**6) for a in pi])
            print("midpoint scores x 1e6",*[int(a*10**6) for a in z])
            c3,c4=[sum(prob*v**j for prob,v in zip(pi,z)) for j in (3,4)]
            check(abs(c3)<F(".0419") and c4<F("3.5595"))
        def line(a):
            return sum(2*x*v-x*x*r for x,v,r in zip(z,G,pool(a)))/n
        lo,hi=line(q),line(w)
        ca,cb,cc,cd=[F(sum(map(abs,pool(v))),unit) for v in (y,*zip(*tx))]
        print(label,"support lower x 1e9",int(lo*10**9),int(hi*10**9),
              "E TX traceless T abs upper x 1e9",*[1+int(v*10**9) for v in (ca,cb,cc,cd)])
        check(F(".958025")<min(lo,hi)<=max(lo,hi)<1)
        check(ca<F(".008") and cc<F(".135") and cd<F(".15"))

def contrasts():
    coeff=F("1.098")
    err=F("1e-8")
    signed=F(".16")
    T,X=map(F,[".955475135","-.040207056"])
    cp,cn=map(F,["-.014588719",".959287761"])
    guard=F(".0001")*F("4.196")+F("1e-6")
    loT=signed*(T+F(".003734685")-coeff*cp)-guard
    loX=signed*(-X+F(".005437163")+coeff*cn)-guard
    # Nonzero trace candidate for the time window only.
    a=1-T+err
    tr=(3*a+T+cp+2*err)/F(".995")
    alt=signed*(T-coeff*cp)-F(".135")*(signed*a+F("1.84")*tr/3-1)-F(".0001")*F("2.135")-F("1e-6")
    check(loT>F(".1555") and loX>F(".1753") and alt>F(".199"))
    print("necessary x 1e9",*[int(v*10**9) for v in (loT,loX,alt)])


def moments(Q,out,h):
    # Construct the three upper matrices by summing coefficients with
    # a common denominator, using the same rounded h as in the generator.
    reject=out[0][-1]
    for sign in (-1,1):
        positive(block([F(a+b,10)-sign*z-F("0.0000002")*unit*(k<3)
                        for k,(a,b,z) in enumerate(zip(reject[0],out[1][-1][0],reject[1]))]))
    ratio=1/(1-(last/2)**2/(4*s))
    d=den*3958//10000
    for sign,order,target in [(1,3,F("2.39")),(-1,3,F("2.39")),(1,4,F(104))]:
        # g is d times the signed reference. Coefficients multiply
        # P=(left+right)/2, signed H and the midpoint B respectively.
        S=[0]*9
        z0=ratio.denominator
        for j,(left,right) in enumerate(zip(*out)):
            g=sign*h[j]
            r=max(g,0)
            if order==3:
                c=73*d+2*r
                a=r**3-3*r*r*g+c*g*g
                b=3*r*r-2*c*g
            else:
                c=(73*d)**2+146*d*abs(g)+3*g*g
                a=-3*g**4+c*g*g
                b=4*g**3-2*c*g
            if j==8625:
                a=(d//5)**order
                b=c=0
            coeff=(a*z0,2*sign*b*d*z0,2*c*d*d*ratio.numerator)
            aa,bb,cc=coeff
            for k in range(9):
                S[k]+=aa*(left[0][k]+right[0][k])+bb*left[1][k]+cc*left[2][k]
        matrix=block([F(z,2*d**order*z0*unit) for z in S])
        positive([[target*x-y for x,y in zip(a,b)] for a,b in zip(mat(Q),matrix)])
        print("raw majorant",order,sign,"below",target)

def check_transfer():
    check(F(".06")<F(".16")*F("5/8")**2 and F(".06")<F(".0097")*F("5/2")**2)
    check(F(".95662")+2*(146*F("3e-8")+73**2*F("5e-10")+F("1.6e-6")+F("1e-10"))/F(".995")<F(".95665"))
    check(F(".958041687")-F("2e-7")>F(".958041"))
    check(2*((F(5,8)/4)**2+(F(5,2)/4)**2)<1)
    check(7/u<18 and 73**2+146*18+3*18**2<9100)
    check(2*9100*18+4*18**3<360000 and 2*110*18+3*18**2<5000)
    check(3*18**4+9100*18**2<4000000 and 2*18**3+110*18**2<50000)
    for order,a,b,c,guard in ((3,50000,5000,110,F(".01")),(4,4000000,360000,9100,F(1))):
        check(a*F("5e-10")+b*F("3e-8")+c*F("1.6e-6")+F("104e-10")<F(".995")*guard)

def run():
    check_transfer()
    Q,out,tx,h=family()
    contrasts()
    for rows in out:
        chart(Q,rows)
    witness(Q,out,tx)
    moments(Q,out,h)
    src=Path(__file__).with_name("cover.c").read_bytes()
    check(sha256(src).hexdigest()=="329429abfec35b9613382ec839b0595d0a9153d151bdbba75f5f339754938a70")
    with TemporaryDirectory() as d:
        app=Path(d)/"cover"
        subprocess.run(["/usr/bin/cc","-std=c11","-Werror","-Wall","-Wextra","-O3",
                        "-x","c","-","-o",app],input=src,check=True)
        for i,rows in enumerate(out):
            data=" ".join(map(str,Q))+"\n"+"".join(" ".join(map(str,(*e,*g,*b,y)))+"\n" for e,g,b,y in rows)
            line=subprocess.run([app],input=data.encode("ascii"),stdout=subprocess.PIPE,check=True)
            print("endpoint",i,line.stdout.decode("ascii").strip())
    print("PASS")

if __name__=="__main__":
    run()
