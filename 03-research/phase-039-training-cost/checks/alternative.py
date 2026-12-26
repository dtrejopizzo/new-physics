"""Changing the incident calibration state with the same edge and eight bright labels."""
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path
from hashlib import sha256
from tempfile import TemporaryDirectory
import subprocess

def main():
    p=Path(__file__).with_name("frontier.py")
    if sha256(p.read_bytes()).hexdigest()!="7d9184e654b1b838adbd2753bb3c54eb63ebab6b3bbb4bd8d25b37b0c240dda3":
        raise ArithmeticError("frontier dependency")
    f=run_path(str(p))
    check,unit=f["check"],f["unit"]
    f["weights"][:]=[F(i,100) for i in (91,8,1)]
    P,H,E,_=f["arrays"]()
    code=f["source"]("suffix.c","df739863412a3c52fa71c782fee755052a70d8bbbb1e38749399d6862ff97471").read_bytes()
    def line(centers):
        centers=list(map(F,centers.split()))
        g=[min(range(len(centers)),key=lambda i:abs(centers[i]*p-h)) for p,h in zip(P[:-1],H[:-1])]
        g.append(len(centers))
        def pool(x):
            v=[0]*(len(centers)+1)
            for i,j in enumerate(g):
                v[j]+=x[i]
            return v
        z=[F(h,p) for p,h in zip(pool(P),pool(H))]
        check(max(map(abs,z))<3)
        return lambda a:sum(2*x*y-x*x*w for x,y,w in zip(z,pool(H),pool(a)))/unit
    four=line("-1.75 -.41 .41 1.75")
    free=line("-2.61987 -1.37156 -.72914 -.22860 .28216 .73119 1.43682 2.52682")
    lam=F(".033")
    r=[round(z*lam*unit) for z in E]
    with TemporaryDirectory() as folder:
        binary=Path(folder)/"suffix"
        subprocess.run(["/usr/bin/cc","-std=c11","-O3","-x","c","-","-o",binary],input=code,check=True)
        for sign in (-1,1):
            A=[round(p+sign*F(".000393")*h) for p,h in zip(P,H)]
            check(all(p>0 and abs(h)<15*p for p,h in zip(A,H)) and abs(sum(A)-unit)<20000)
            clip=sum(F(max(0,abs(h)-14*p)**2,p*unit) for p,h in zip(A,H))
            check(clip<F("1e-7"))
            print("clip upper x 1e12",1+int(clip*10**12))
            data="".join(f"{p} {h} {z}\n" for p,h,z in zip(A[:-1],H,r))
            zero,v=map(int,subprocess.run([binary],input=data.encode(),check=True,stdout=subprocess.PIPE).stdout.split())
            base=clip+F(H[-1]**2,A[-1]*unit)+F(1,4*96**2)+F("3e-12")
            upper=base+F(v,10**13)+F(abs(r[-1]),unit)-lam*F(".1017")
            print("edge",sign,"four free priced unpriced x 1e9",int(four(A)*10**9),int(free(A)*10**9),1+int(upper*10**9),1+int((base+F(zero,10**13))*10**9))
            check(F(".82")<four(A)<upper<free(A)<base+F(zero,10**13))
    print("PASS")

if __name__=="__main__":
    main()
