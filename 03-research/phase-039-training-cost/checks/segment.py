"""One fixed free encoder and every event-capable encoder on edge zero."""
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path
from hashlib import sha256
from tempfile import TemporaryDirectory
import subprocess


p=Path(__file__).with_name("frontier.py")
if sha256(p.read_bytes()).hexdigest()!="7d9184e654b1b838adbd2753bb3c54eb63ebab6b3bbb4bd8d25b37b0c240dda3":
    raise ArithmeticError("frontier dependency")
f=run_path(str(p))
check,unit,centers=[f[k] for k in ("check","unit","centers")]


def main():
    P,H,E,D=f["arrays"]()
    labels=[min(range(8),key=lambda i:abs(centers[i]*p-h)) for p,h in zip(P[:-1],H[:-1])]
    labels.append(8)
    def group(col):
        return [sum(v for v,j in zip(col,labels) if j==k) for k in range(9)]
    Z=[F(h,p) for p,h in zip(group(P),group(H))]
    check(max(map(abs,Z))<3)
    code=f["source"]("suffix.c","df739863412a3c52fa71c782fee755052a70d8bbbb1e38749399d6862ff97471").read_bytes()
    with TemporaryDirectory() as folder:
        binary=Path(folder)/"suffix"
        subprocess.run(["/usr/bin/cc","-std=c11","-O3","-x","c","-","-o",binary],input=code,check=True)
        for sign in (-1,1):
            A=[round(p+sign*F(".000393")*h) for p,h in zip(P,H)]
            check(all(p>0 and abs(h)<14*p for p,h in zip(A,H)) and abs(sum(A)-unit)<20000)
            line=sum(2*h*z-p*z*z for h,p,z in zip(group(H),group(A),Z))/unit
            print("endpoint",sign,"lower line x 1e9",int(line*10**9))
            for tag,y,lam,threshold in [("E",E,F(".019"),F(".1017")),
                                        ("TX",D,F(".007"),F(".156"))]:
                r=[round(z*lam*unit) for z in y]
                data="".join(f"{p} {h} {z}\n" for p,h,z in zip(A[:-1],H[:-1],r))
                base,v=map(int,subprocess.run([binary],input=data.encode(),check=True,stdout=subprocess.PIPE).stdout.split())
                upper=F(H[-1]**2,A[-1]*unit)+F(v,10**13)+F(1,4*96**2)+F("3e-12")+F(abs(r[-1]),unit)-lam*threshold
                check(upper<line<1 and base>0)
                print(tag,"upper and excess x 1e9",1+int(upper*10**9),int((line-upper)*10**9))
    print("PASS")


if __name__=="__main__":
    main()
