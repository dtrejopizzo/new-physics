"""Positive marginal response versus calibration information on a specified probe."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from runpy import run_path
import subprocess
from tempfile import TemporaryDirectory


def check(ok):
    if not ok:
        raise ArithmeticError("ordered-center bound")


def source(file,digest):
    path=Path(__file__).with_name(file)
    check(sha256(path.read_bytes()).hexdigest()==digest)
    return path


w=run_path(str(source("words.py","d4a8779b66b8aafe4e9ee54c0292017032e77869c28e1eeb0efc45a0e085468d")))
fc=w["coh"]
unit=10**17
weights=[F(i,100) for i in (2,93,5)]
u,t,s=w["u"],w["t"],w["s"]
centers=list(map(F,"-2.75877 -1.67180 -.83336 -.23816 .37881 1.00665 1.75144 2.78672".split()))


def arrays():
    table=run_path(str(w["source"]("phase-035-alphabet/checks/table.py",
        "5527c6f7361ef358bfcab4a421651f1150e622f4780b4419f0d4f5472d98a286")))
    raw,overlaps=table["setup"]()
    check(len(raw)==8626 and all(abs(v-r)<=F(".5e-12") for v,r in zip(overlaps,fc["m"])))
    slopes=[]
    rows=[]
    for row in raw:
        p=sum(x*y for x,y in zip(fc["d"],row))/fc["tr"]
        check(p>0)
        a,b=[round(sum(x*y for x,y in zip(v,row[1:]))/p,10) for v in fc["L"]]
        check(a*a+b*b<49)
        slopes.append((a,b))
        rows.append([round(x,19) for x in fc["forms"](row)])
    # Realification. For each Cartesian direction use the first three columns.
    G=fc["G"]
    Ys=[]
    for v in zip(*slopes):
        C=fc["block"]([sum(x*y for x,y in zip(col,v)) for col in zip(*rows)])
        Ys.append(fc["mul"](w["inv"](G),C))
    def coeff(Y):
        first,second=[],[]
        for k in range(9):
            E=fc["block"]([F(i==k) for i in range(9)])
            EY=fc["mul"](E,Y)
            first.append(sum(weights[i]*EY[i][i] for i in range(3)))
            second.append(sum(weights[i]*sum(Y[j][i]*EY[j][i] for j in range(6)) for i in range(3)))
        return first,second
    B=[coeff(y) for y in Ys]
    column=[]
    for (a,b),row in zip(slopes,rows):
        mass=sum(x*y for x,y in zip(row,weights))
        l,k=zip(*[[sum(x*y for x,y in zip(row,v)) for v in pair] for pair in B])
        g=(a*mass-l[0])/u
        noise=((a*a+b*b)*mass-2*(a*l[0]+b*l[1])+sum(k))/u**2
        column.append((round(mass+s*noise+2*t*g,20),round(g,20)))
    den=sum(x for x,_ in column)
    check(1<den<F("1.00011") and abs(sum(y for _,y in column))<F("1e-15"))
    P=[round(x*unit/den) for x,_ in column]
    H=[round(y*unit/den) for _,y in column]
    check(abs(sum(P)-unit)<5000 and all(p>0 and abs(g)<14*p for p,g in zip(P,H)))
    E=[sum(x*y for x,y in zip(row[1:],fc["L"][1])) for row in raw]
    D=[row[1]-F("1.098")*row[4]-F(".04")*row[0] for row in raw]
    return P,H,E,D


def main():
    P,H,E,D=arrays()
    reject=F(H[-1]**2,P[-1]*unit)
    groups=[min(range(8),key=lambda i:abs(centers[i]*p-h)) for p,h in zip(P[:-1],H[:-1])]
    groups.append(8)
    def pool(x):
        r=[0]*9
        for i,a in zip(groups,x):
            r[i]+=a
        return r
    free=sum(F(h*h,p*unit) for p,h in zip(pool(P),pool(H)))
    print("bright grid 2689 free witness x 1e9",int(free*10**9))
    code=source("suffix.c","df739863412a3c52fa71c782fee755052a70d8bbbb1e38749399d6862ff97471").read_bytes()
    with TemporaryDirectory() as folder:
        binary=Path(folder)/"suffix"
        subprocess.run(["/usr/bin/cc","-std=c11","-O3","-x","c","-","-o",binary],input=code,check=True)
        for tag,y,lam,threshold in [("E",E,F(".019"),F(".1017")),
                                    ("TX",D,F(".007"),F(".156"))]:
            r=[round(z*lam*unit) for z in y]
            data="".join(f"{p} {h} {t}\n" for p,h,t in zip(P[:-1],H,r)).encode()
            f,v=map(int,subprocess.run([binary],input=data,check=True,stdout=subprocess.PIPE).stdout.split())
            correction=F(1,4*96**2)+F("1e-12")
            base=reject+F(f,10**13)+correction
            bound=reject+F(v,10**13)+correction+F(abs(r[-1]),unit)-lam*threshold+F("1e-12")
            actual=sum(map(abs,pool(y)))
            check(free<base<free+F(".000030") and actual<threshold)
            print(tag,"free contrast upper x 1e6",1+int(actual*10**6),
                  "free ceiling and constrained ceiling x 1e9",1+int(base*10**9),1+int(bound*10**9))
            print(tag,"signed excess x 1e9",int((free-bound)*10**9))
            check(free>bound)
    print("PASS")


if __name__=="__main__":
    main()
