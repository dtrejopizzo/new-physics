"""Check one common response and all preparation boxes on both detector endpoints."""
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory
import subprocess

def check(ok):
    if not ok:
        raise ArithmeticError("Fourier window comparison")

def pinned(name,digest):
    f=Path(__file__).with_name(name)
    check(sha256(f.read_bytes()).hexdigest()==digest)
    return f

r=run_path(str(pinned("region.py","61bbb005e36c182db6756c37a4976f28d77ef2eed3679cc97038d2f927cd2772")))
unit=r["unit"]
prices=[-234,8322,-3255,7981,-8962,-897,1942,982,72415]
events=[[955475135,-3734685,1213473,-14588719,-315597,818347,175949,-2207431],[-40207056,5437163,1695360,959287761,-7258986,3054298,-714850,-412106]]

def controls():
    for s,row in zip([1,-1],events):
        y=[F(s*i,10000) for i in prices]
        r=[F(i,10**9) for i in row]
        err=F("1e-8")
        if y[0]<0:
            a=1-max(r[0],r[3])+err
            tr=(3*a+r[0]+r[3]+2*err)/F(".995")
        else:
            a=max(-r[0],-r[3])-err
            tr=(3*a+r[0]+r[3]-2*err)/F("1.005")
        norm=abs(y[0])+F("2.02")*sum(map(abs,y[1:]))
        guard=F(".16")*sum(map(abs,y[1:]))*err+F("2.3e-9")*sum(map(abs,y))+F("1e-10")
        val=F(".16")*sum(x*v for x,v in zip(y[1:],r))+y[0]*(F(".16")*a+F("1.84")*tr/3-1)-F(".0001")*norm-F("1e-6")
        print(s,"trace norm upper x 1e6",int(norm*10**6),"threshold lower x 1e9",int(val*10**9))
        if guard>=F("1e-6") or val<=F(".1327"):
            raise ArithmeticError("window threshold")
    check(F(".078")<F(".2")*F(5,8)**2 and F(".0624")<F(".01")*F(5,2)**2)
    def loss(z):
        return 2*(2*z*F("3e-8")+z*z*F("5e-10")+F("1.6e-6")+F("1e-10"))/F(".995")
    check(loss(73)<F(".000020") and loss(F("3.5"))<F(".000004"))
    check(F(".2")/(1-F(".2")*F(".000393"))<F(".201"))
    for a,b in zip((958041687,958074547),(958015,958048)):
        check(a-200-1000*(b+4)>22000)
    check(F(958015+958048+8,2*10**6)<F(".958036"))
    check(513*(1+F(24,100))**(-100)<F("1e-6"))

def price_rows():
    setup=run_path(str(r["fc"]["source"]("phase-035-alphabet/checks/table.py",
        "5527c6f7361ef358bfcab4a421651f1150e622f4780b4419f0d4f5472d98a286")))["setup"]
    rows,_=setup()
    check(len(rows)==8626)
    return [round(sum(v*z for v,z in zip(row,prices))*unit/10000) for row in rows]

def extreme(q,rows):
    r["chart"](q,rows)
    B=[sum(v) for v in zip(*(row[2] for row in rows))]
    for t in (".078 -.2 0",".0624 0 -.01"):
        target=list(map(F,t.split()))+[F(0)]*6
        r["positive"](r["block"]([z+(F(".955")*w-b)/unit-F(".0002")*(i<3)
                         for i,(z,w,b) in enumerate(zip(target,q,B))]))

def signal(out,y):
    quad=r["quadratic"]
    z=[int(c*10**5) for c in r["centers"]]
    masses=[0]*9
    for i,(l,t,c) in enumerate(zip(*out,y)):
        p=quad(l[0])+quad(t[0])
        g=2*quad(l[1])
        check(p>0)
        j=8 if i==8625 else min(range(8),key=lambda k:abs(z[k]*p-g*10**5))
        masses[j]+=c
    upper=1+sum(map(abs,masses))*10**9//unit
    check(upper<67300000)
    print("free common contrast upper x 1e9",upper)

def middle(out):
    ratio=F('1.055')/(1-F('.000393')**2/(4*F('.000053')))
    data=[]
    for i,((e,h,b,_),(f,_,d,_)) in enumerate(zip(*out)):
        E=[(x+y)//2 for x,y in zip(e,f)]
        B=[round(v*ratio) for v in b]
        if i==8625:
            B=[round(F(x+y,2)*F('1.055'))+100*(j<3) for j,(x,y) in enumerate(zip(b,d))]
        data.append((E,h,B,0))
    return data

def permute(v,chart):
    a,b,c,x,y,z,t,f,g=v
    if chart==2:
        return [b,a,c,x,-y,f,g,z,t]
    if chart==3:
        return [c,b,a,f,-g,z,-t,x,-y]
    return v

def wider_rows(out,h,sign):
    # B plus .015 times the FGR5 majorant of the signed positive cube.
    scale=1/(1-F('.000393')**2/(4*F('.000053')))
    for i,((e,H,b,_),(f,_,d,_)) in enumerate(zip(*out)):
        E=[(x+y)//2 for x,y in zip(e,f)]
        g=F(sign*h[i],3958000000)
        p=max(g,0)
        c=73+2*p
        a=p**3-3*p*p*g+c*g*g
        l=sign*(3*p*p-2*c*g)
        if i==8625:
            B=[round(F(x+y,2)*F('1.055'))+100*(j<3) for j,(x,y) in enumerate(zip(b,d))]
        else:
            B=[round((1+F('.015')*c)*scale*z+F('.015')*(a*x+l*y)) for x,y,z in zip(E,H,b)]
        yield E,H,B

def all_charts(app,q,out,h,sign):
    pe,he,be=map(F,("5.01e-10","3e-8","1.6e-6"))
    lam=F(".015")
    check(2*73+3*lam*73**2<390 and 73**2+2*lam*73**3<17100)
    check((2+6*lam*15)/8<F(".42"))
    err=be+lam*(50000*pe+5000*he+110*be)+F("1e-12")
    check(2*(390*he+17100*pe+err+F("1e-10"))/F(".995")<F(".000060"))
    cap=958120-sign*627
    rows=list(wider_rows(out,h,sign))
    lines=[]
    for chart in (1,2,3):
        def line(v):
            return " ".join(map(str,permute(v,chart)))
        data=line(q)+"\n"+"".join(line(e)+" "+line(g)+" "+line(b)+" 0\n" for e,g,b in rows)
        test=subprocess.run([app,str(cap),str(chart)],input=data.encode("ascii"),
                            stdout=subprocess.PIPE,check=True)
        lines.append("all scores chart "+str(chart)+" "+test.stdout.decode("ascii").strip())
    return lines


def run():
    controls()
    q,out,_,h=r["family"]()
    for rows in out:
        extreme(q,rows)
    check((1+F("1.5")*F(".0525"))**2<F("1.055")*(1+F(".105")))
    check(2*(8*F("3e-8")+14*F("5.01e-10")+F("1.7e-6")+F("1e-10"))/F(".995")<F(".000004"))
    check(max(957546+627,958800-627)+4<958180)
    y=price_rows()
    signal(out,y)
    src=pinned("windows.c","69ce7c45e50eb3bfa3e72539fc7d95d2f5ef12391829e4401bcb3ec48314d948").read_bytes()
    with TemporaryDirectory() as d:
        app=Path(d)/"windows"
        subprocess.run(["/usr/bin/cc","-std=c11","-Werror","-Wall","-Wextra","-O3",
                        "-x","c","-","-o",app],input=src,check=True)
        def cover(i):
            rows=out[i] if i<2 else middle(out)
            ys=y if i<2 else [0]*len(rows)
            data=" ".join(map(str,q))+"\n"+"".join(" ".join(map(str,(*e,*g,*b,v)))+"\n"
                             for (e,g,b,_),v in zip(rows,ys))
            lines=[]
            caps=(954980,(958015,958048)[i]) if i<2 else ((957546,958800)[i-2],)
            for cap in caps:
                s=subprocess.run([app,str(cap)],input=data.encode("ascii"),
                                 stdout=subprocess.PIPE,check=True)
                lines.append(s.stdout.decode("ascii").strip())
            return lines
        def wider(sign):
            return all_charts(app,q,out,h,sign)
        with ThreadPoolExecutor(max_workers=4) as pool:
            for i,lines in enumerate(pool.map(cover,range(4))):
                for line in lines:
                    print("endpoint" if i<2 else "midpoint",i if i<2 else i-2,line)
            for lines in pool.map(wider,(1,-1)):
                for line in lines:
                    print(line)
    print("PASS")

if __name__=="__main__":
    run()
