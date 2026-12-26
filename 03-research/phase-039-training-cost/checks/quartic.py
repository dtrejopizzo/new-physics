"""Check a fourth moment envelope across three full complex probe charts."""
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory
import subprocess

def check(ok):
    if not ok:
        raise ArithmeticError("raw score quartic")

def pinned(name,digest):
    f=Path(__file__).with_name(name)
    check(sha256(f.read_bytes()).hexdigest()==digest)
    return f

r=run_path(str(pinned("region.py","61bbb005e36c182db6756c37a4976f28d77ef2eed3679cc97038d2f927cd2772")))
unit=r["unit"]
def permute(v,chart):
    a,b,c,x,y,z,t,f,g=v
    if chart==2:
        return [b,a,c,x,-y,f,g,z,t]
    if chart==3:
        return [c,b,a,f,-g,z,-t,x,-y]
    return v

def matrices(out,h):
    scale=1/(1-F(".000393")**2/(4*F(".000053")))
    for i,((e,H,b,_),(f,_,_,_)) in enumerate(zip(*out)):
        E=[(x+y)//2 for x,y in zip(e,f)]
        g=F(h[i],3958000000)
        check(abs(g)<18)
        c=73**2+146*abs(g)+3*g*g
        a=c*g*g-3*g**4
        l=4*g**3-2*c*g
        check(abs(a)<4000000 and abs(l)<360000 and c*scale<9100)
        B=([round(a*x+l*y+c*scale*z) for x,y,z in zip(E,H,b)] if i<8625
           else [round(F(x,625)) for x in E])
        yield E,H,B

def run():
    q,out,_,h=r["family"]()
    pe,he,be=map(F,("5.01e-10","3e-8","1.6e-6"))
    err=4000000*pe+360000*he+9100*be+F("1e-12")
    trans=2*(4*73**3*he+3*73**4*pe+err+30*F("1e-10"))/F(".995")
    check(trans<F(".3"))
    print("transfer x 1e6 upper",1+int(trans*10**6))
    rows=list(matrices(out,h))
    check(len(rows)==8626)
    src=pinned("quartic.c","f572627e727cdfe2d0650fd4117719a11b4c98b2921ed034097aedf67c438a31").read_bytes()
    with TemporaryDirectory() as d:
        app=Path(d)/"quartic"
        subprocess.run(["/usr/bin/cc","-std=c11","-Wall","-Wextra","-Werror","-O3","-ftrapv",
                        "-x","c","-","-o",app],input=src,check=True)
        def cover(chart):
            def line(v):
                return " ".join(map(str,permute(v,chart)))
            data=line(q)+"\n"+"".join(line(e)+" "+line(g)+" "+line(b)+"\n" for e,g,b in rows)
            result=subprocess.run([app],input=data.encode("ascii"),stdout=subprocess.PIPE,check=True)
            return "chart "+str(chart)+" "+result.stdout.decode("ascii").strip()
        with ThreadPoolExecutor(max_workers=3) as pool:
            for line in pool.map(cover,(1,2,3)):
                print(line)
    print("PASS")

if __name__=="__main__":
    run()
