"""Export and audit a finite frozen alphabet, one uniform draw on each axis."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from hashlib import sha256
from io import StringIO
from pathlib import Path
from runpy import run_path

def check(ok):
    if not ok:
        raise ArithmeticError("digital table check")

def module(name,digest):
    path=Path(__file__).resolve().with_name(name)
    check(sha256(path.read_bytes()).hexdigest()==digest)
    with redirect_stdout(StringIO()):
        return run_path(str(path))

e=module("error.py","c337f60b38798911b77ec5e0efd86d739ecb66bfcbc2ef2e2067f1e4d589107c")
z=module("eight.py","8c06e12d9223b1a0140eb9a303010da708711f3f22d2d56b332b5761b3d729b4")
with redirect_stdout(StringIO()):
    tb=e["dependency"]("table.py","5527c6f7361ef358bfcab4a421651f1150e622f4780b4419f0d4f5472d98a286")
    A=e["grouped"](tb)
dual=[e["coord"](t) for t in zip(*e["inverse"](A))]
Q=z["Q"]
P=e["P"]
dot=e["dot"]
scale=2**28

def cutoffs(tag,rows):
    # Each row is the event matrix in the real convention of ACS form().
    # Omit the final bin, obtained by complement on the digital grid.
    check(len(rows)==(15 if tag=="E" else 204))
    stack=[]
    for h in rows:
        x=[F(23,25)*dot(P,h)/3+F(2,25)*dot(y,h) for y in dual]
        check(min(x)>0)
        stack.append(x)
    tables=[]
    for j,v in enumerate(zip(*stack)):
        s=F(0)
        cuts=[0]
        for a in v:
            s+=a
            cuts.append(round(s*scale))
        check(s<1)
        cuts.append(scale)
        probs=[b-a for a,b in zip(cuts,cuts[1:])]
        check(min(probs)>=0 and sum(probs)==scale)
        tables.append(probs)
        print(tag,j,*cuts[1:-1])
    diam=max(sum(abs(a-b) for a,b in zip(v,w))//2 for v in tables for w in tables)
    print(tag,"diameter units",diam)
    bound=F(len(rows)+1,2*scale)+F(1,10**7)+F(5001,10**7)*F(diam,scale)
    check(bound<F(".0005"))
    print(tag,"TV upper x 1e9",int(bound*10**9)+1)

energy=[]
for a,c in zip(z["aux"][:15],z["bins"][:15]):
    energy.append([F(a,128*Q**3)]*3+[F(x,128*Q**4) for x in c])
cutoffs("E",energy)
time=[]
for k in range(-16,17,2):
    coeff=z["acs"]["form"](z["data"][k])
    K=e["DEN"]*6**65*2*Q**2
    ends=[[e["antiderivative"](v,i,6) for v in coeff] for i in range(-6,7)]
    for a,b in zip(ends,ends[1:]):
        time.append([F(y-x,K) for x,y in zip(a,b)])
cutoffs("T",time)
print("PASS")
