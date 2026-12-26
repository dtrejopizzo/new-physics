"""Finite signed-probe price certificate. Standard library, rational bounds."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from hashlib import sha256
from io import StringIO
from math import isqrt
from pathlib import Path
from runpy import run_path


def check(ok):
    if not ok:
        raise ArithmeticError("probe cost")


path=Path(__file__).with_name("late.py")
check(sha256(path.read_bytes()).hexdigest()=="29ee755aef0f393a2346831525e56bd1dc42fa5f299cad75a37ba16e6f9b8437")
with redirect_stdout(StringIO()):
    d=run_path(str(path))
A,Ai,P,Q,add,mul,scale,pd,solve,dot,adj,I,W=[d[k] for k in
    ("A","Ai","P","Q","add","mul","scale","pd","solve","dot","adj","I","W")]
ix=range(4)
def root(x):
    unit=10**14
    a=x*unit**2
    return F(isqrt(a.numerator//a.denominator),unit)


# The dephased inverse correlation matrix is sign coherent.
check(all((-1)**(i+j)*Ai[i][j]>0 for i in ix for j in ix))
size=sum(abs(Ai[i][j])*root(A[i][i]*A[j][j]) for i in ix for j in ix)
check(size>4644)
x=F(1,9288)
q,r=F(".998"),F(".878")
check(q*(4+r)**2+1-q<25*F(".95"))
loss=F(".000000838")
check((1-q)*(1-q+q*(1-r*r)*x)>(1-loss-q*(1-(1-r)*x))**2)
mix=F(".077")
check((1-r)*(root(x)+F("1e-14")+x)*mix<F(".0001"))
for n,b in [(2800000,loss),(4000000,loss*F(".98")*(1-2*mix)**2)]:
    # exp(n b/(1-b)) upper bounded by Taylor and a geometric tail.
    t=n*b/(1-b)
    term=total=F(1)
    for k in range(1,30):
        term*=t/k
        total+=term
    check(t<3)
    total+=term/9
    check(4*F(".0022")*F(".9978")*total**2<1)
print("excluded launches: 2800000 clean, 4000000 robust")

# Certify inverse pole factors and their signed means directly.
ref=d["lib"]["base"]["ref"]
G,D,v,times,gram,p,plus,sc=[ref[k] for k in ("G","D","v","times","gram","p","plus","scale")]
for i in ix:
    b=plus(v[i+1],sc(-G[i+1][0]/G[0][0],v[0]))
    mean=(1/p+gram(times(D,b),times(D,b))/A[i][i]/G[0][0])/2
    cross=abs(gram(times(D,b),times(D,v[0]))/G[0][0])/root(A[i][i]) if i<2 else 0
    check(mean-cross>1/F(".98"))
    check(mean < (F("1.09") if i<2 else F("1.072")))
print("all transmissions below .98, signed inverse means below 1.09 and 1.072")

B=[list(map(F,row.split())) for row in [
    "10.7122544632 -6.8463997847 420.7238464393 -604.7046150089",
    "-6.8463997847 4.9377751311 -301.836857422 412.8734814084",
    "420.7238464393 -301.836857422 31947.2037374499 -43627.2040534322",
    "-604.7046150089 412.8734814084 -43627.2040534322 60757.6154357702"]]
Z=mul(B,A)
T=sum(Z[i][i] for i in ix)
check(F("12.9030")<T<F("12.9032"))
J=mul(W,Z)
JJ=mul(J,adj(J))
pd(mul(A,Z))
pd(mul(A,add(scale(Z,T-F("2.60")),JJ,-1)))
pd(mul(A,add(scale(add(scale(Z,F(".95")),I,-1),T-1),JJ,-1)))
check((1-F(".95")**2)*F("2.60")/2>F(".1265"))
check((5-F(".1265"))**2>25*F(".95"))
print("both prices positive, null deficit > .1265")

# Projected signed columns, in real frame coordinates.
caps=[("2.92",".52",".56"),("12.27","12.49","1.76"),
      ("17.71","18.93","1.67"),("17.71","17.89","1.44")]
for block,(a,b,h) in enumerate(caps):
    pair=[P,Q] if block<2 else [add(I,P,-1),add(I,Q,-1)]
    rows=[]
    for i in range(2*(block//2),2*(block//2)+2):
        y=solve(add(*pair),[row[i] for row in B])
        check(root(A[i][i])>F(".01"))
        check(dot(y,y)*A[i][i]<100**2)
        rows.append([sum(m[k]*y[k] for k in ix)*root(A[i][i]) for m in pair[block%2]])
    u,w=rows
    diff=[x-y for x,y in zip(u,w)]
    length=root(dot(diff,diff))
    check(length>3)
    check(max(dot(u,u),dot(w,w))<20**2)
    # True projected vector error < .001. Unit difference error < .004/length.
    for row,cap in zip(rows,(a,b)):
        c=abs(dot(row,diff))/length
        err=F(".001")+root(dot(row,row))*F(".00401")/length+F(".000001")
        # A bound on the projector change uses sin of the angle <= .002/(length-.002).
        perp=dot(row,row)-dot(row,diff)**2/dot(diff,diff)
        check(c+err<F(cap))
        perp_err=F(".001")+root(dot(row,row))*F(".00201")/(length-F(".002"))+F(".000001")
        check(F(h)>perp_err and perp<(F(h)-perp_err)**2)
check(100*F(".000001")*(1+2/F(".30"))+F("1e-9")<F(".001"))
check(F(".913")**2>F(5,6) and F(".817")**2>F(2,3))
width=F(0)
for k,caps0 in enumerate(caps):
    a,b,h=map(F,caps0)
    width+=(F("1.09")*(a+b+2*h) if k<2 else
            F("1.072")*(F(".913")*(a+b)+F(".817")*2*h))
check(F("2.237")**2>5 and F("2.237")*width<252)
cut=F("12.827")
guard=F(".025")+252*F(".0001")
check(T-F(".1265")+guard<cut<F(".998")*T-guard)
d["tail"](320000000,"252",".025",".0022")
print("oriented range below 252, cut 12.827, attempts <= 320000016")
risk=F(".0022")
check((4*risk*(1-risk))**259 < risk**200)
print("continuous count factor below 2.59")
print("PASS")
