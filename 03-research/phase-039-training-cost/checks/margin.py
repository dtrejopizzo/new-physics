"""Calibration loss at one coherent probe under a constraint on fitted centroids."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from runpy import run_path
def check(ok):
    if not ok:
        raise ArithmeticError("margin test")
def load():
    p=Path(__file__).resolve().with_name("volume.py")
    check(sha256(p.read_bytes()).hexdigest()=="e693beb10d399b795f07f50a7b49768306f28acbfc32bb80ecb1ed189bcf1d46")
    return run_path(str(p))
def test(raw,cols,fc,G,mul,block,forms):
    I=block([1,1,1,0,0,0,0,0,0])
    J=I
    delta=[[x-y for x,y in zip(r,t)] for r,t in zip(I,G)]
    for _ in range(4):
        J=[[x+y for x,y in zip(r,t)] for r,t in zip(mul(delta,J),I)]
    v=[[row[0] for row in mul(J,block(c))] for c in cols[:2]]
    Z=[(103,-221),(-255,181),(203,199),(762,12),(151,821),(-911,413),(-388,-358),(291,-682)]
    check(all(a*a+b*b<1002**2 for a,b in Z))
    scale=10**17
    lam=F(".008")
    yword=[0]*8
    charge=F(0)
    for row in raw[:-1]:
        p=sum(x*y for x,y in zip(fc["d"],row))/fc["tr"]
        h=[round(sum(x*y for x,y in zip(w,row[1:]))/p,10) for w in fc["L"]]
        m=block(forms(row))[0]
        g=[a*row[0]-sum(x*y for x,y in zip(m,t)) for a,t in zip(h,v)]
        L=sorted((round(scale*(2000*(a*g[0]+b*g[1])-(a*a+b*b)*row[0])/10**6),j)
                 for j,(a,b) in enumerate(Z))
        j=L[-1][1]
        y=round(row[3]*scale)
        yword[j]+=y
        charge+=max(0,2*lam*abs(y)-(L[-1][0]-L[-2][0]))
    absolute=F(sum(map(abs,yword)),scale)+abs(raw[-1][3])
    penalty=lam*(F(".1015")-absolute)-charge/scale
    print("response x 1e9 <=",1+int(absolute*10**9),"round margin x 1e9 >=",int(penalty*10**9))
    u=F(".3958")
    s=F(".000394")*F("1.63")*u/5
    cost=2*F(".000009")+2*s*F("1.002")**2+(1+2*s)*F(".012")**2
    gain=(penalty-cost)/((1+2*s)*u*u)
    print("scaled trace gap x 1e9 >=",int(gain*10**9))
    check(F(".32")/F("3.142")-F(".0002")>F(".1016"))
    check(absolute<F(".020505762") and penalty>F(".000354812"))
    check(gain>F(".000579"))
    check(gain+F(".012")**2/u**2>F(".00149"))
    print("PASS")
if __name__=="__main__":
    v=load()
    raw,_=v["tb"]["setup"]()
    test(raw,v["fc"]["moments"](raw),*[v[k] for k in ["fc","G","mul","block","forms"]])
