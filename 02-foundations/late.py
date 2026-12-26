"""Rational checks for binary output control, physical contrasts and power."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path


def check(ok):
    if not ok:
        raise ArithmeticError("late output sign")


def tail(n, width, margin, cap):
    x = 2*n*F(margin)**2/F(width)**2
    term = total = F(1)
    for j in range(1, 50):
        term *= x/j
        total += term
    check(1/total < F(cap))


lam, u, v = map(F, (".070639", ".981868", "1.61566"))
upper = (F("23.75")*lam+max(2*(1-2*lam)*u-lam, v)
         + max(2*(1-2*lam)/u-16*lam, 1/v))
check(upper < F("3.91229"))
r, w = F(".98902588"), F(".9710928")
check((r+4*w)**2 <= F("23.75"))
check(0 < F("3.91227")-4*r*w and
      (F("3.91227")-4*r*w)**2 < 4*(1-r*r)*(1-w*w))
check(r*(r+4*w) > 1-w*w and w*(r+4*w) > (1-r*r)/4)
print("five-mode null optimum between 3.91227 and 3.91229")
bias = F("10.21")*F(".0001")
guard = F(".029")+bias
check(F(".9")*upper+F(".1")*4+guard < F("3.9515"))
check(F("3.9515")+guard < F("3.992")*(1-F(".1")**2/4))
tail(400000,"10.21",".029",".0016")
print("late bit cut 3.9515, .10 rad and .10 flagged fraction, one-sided < .0016")

path = Path(__file__).with_name("weak.py")
check(sha256(path.read_bytes()).hexdigest() ==
      "3f7c73755438e833b28faef30534f1270098d44d3c7653085efa7027bfefc50a")
with redirect_stdout(StringIO()):
    lib=run_path(str(path))
A,P,Q,solve,dot,mul=[lib[k] for k in ("A","P","Q","solve","dot","mul")]
add,scale,pd=[lib["base"][k] for k in ("add","scale","pd")]
ix=range(4)
I=[[F(i==j) for j in ix] for i in ix]
W=[[F(i==j)*(1 if i<2 else -1) for j in ix] for i in ix]
Ai=[solve(A,row) for row in I]
def adj(m):
    return mul(mul(Ai,list(zip(*m))),A)


Y=mul(W,adj(W))
Z=add(I,Y,F(".105"))
T=sum(Z[i][i] for i in ix)
check(F("11.2606")<T<F("11.2607"))
# Trace divided by dimension bounds the largest squared singular value.
check(sum(Y[i][i] for i in ix)>4*4**2)
J=mul(W,Z)
JJ=mul(J,adj(J))
pd(mul(A,add(scale(Z,8),JJ,-1)))
c=F(".87")
pd(mul(A,add(scale(add(scale(Z,F(".95")),I,-c),T-c),JJ,-1)))
check((1-F(".95")**2)*(T-8)/2 > c*F(".126"))
check(F("4.874")**2>F("23.75"))
check((F("4.6")**2+F("1.2")**2)/25<F(".91"))
print("oblique transfer weight trace in (11.2606,11.2607), both matrix prices positive")
bounds=[("3.36","11.11"),("1.07","11.27"),("15.21","17.92"),("16.43","17.87")]
for i in ix:
    dual=[row[i] for row in mul(Z,Ai)]
    pair=[[[m[l][k] if i<2 else int(l==k)-m[l][k] for k in ix] for l in ix] for m in (P,Q)]
    trial=solve(add(*pair),dual)
    check(dot(trial,trial)*A[i][i]<100**2)
    for m,limit in zip(pair,bounds[i]):
        part=[sum(m[l][k]*trial[k] for k in ix) for l in ix]
        check(dot(part,part)*A[i][i]<(F(limit)-F(".001"))**2)
check(F("3.163")**2>10 and sum(F(x) for row in bounds for x in row)*F("3.163")/F(".8")<375)
cost=F(".006")+375*F(".0001")
check(T-c*F(".126")+cost < F("11.19455") < F(".998")*T-cost)
tail(12000000000,"375",".006",".0022")
print("physical cut 11.19455, total range below 375, one-sided < .0022")
print("PASS")
