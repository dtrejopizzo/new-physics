"""Rational witnesses for equal-prior, balanced sign scores. No numerical libraries."""
from pathlib import Path
from runpy import run_path
from fractions import Fraction as F
from math import isqrt

d = run_path(str(Path(__file__).with_name("cross.py")))
A, check, pd = (d[k] for k in ("A", "check", "pd"))
I = range(4)
def matrix(rows):
    return [list(map(F, line.split())) for line in rows.splitlines()]
G = matrix("""1 .9610681409273 .948576575346 .9535715767729
.9610681409273 1 .9341974328081 .9113392005283
.948576575346 .9341974328081 1 .9941525677707
.9535715767729 .9113392005283 .9941525677707 1""")
for i in I:
    for j in I:
        a = G[i][j]
        r = F('1e-12')
        check(A[i][j]>0 and (a-r)**2 < A[i][j]**2/(A[i][i]*A[j][j]) < (a+r)**2)
B = matrix(""".78700094180412 0 .17026258836397 .44688612352052
0 .83458566108628 .424527388012 .12650646071636
.17026258836397 .424527388012 .80872412870251 0
.44688612352052 .12650646071636 0 .823000199557""")
C = matrix("""1 .9459759955201 0 0
.9459759955201 1 0 0
0 0 1 .9984030660605
0 0 .9984030660605 1""")
pd(B)
pd(C)
def mul(M,N):
    return [[sum(M[i][k]*N[k][j] for k in I) for j in I] for i in I]
R = mul(mul(B,C),B)
for s in (-1,1):
    pd([[s*(G[i][j]-R[i][j])+F('1e-7')*R[i][j]-4*r*(i==j)
         for j in I] for i in I])
t = sum(B[i][i] for i in I)
lo,hi = [F(1,2)+(1+s*F('1e-7'))*t/10 for s in (-1,1)]
def sqrt_range(x):
    Q = 10**15
    y = isqrt(int(Q*Q*x))
    return F(y,Q), F(y+1,Q)
def pair(i,s):
    j=i+2
    z=sqrt_range(1-A[i][j]**2/(A[i][i]*A[j][j]))[s]
    return F(1,2)+F(2,5)*sqrt_range((1+z)/2)[s]
report=d["report"]
for i in (0,1):
    report("pair "+str(i),pair(i,0),pair(i,1))
early=[(pair(0,s)+pair(1,s))/2 for s in (0,1)]
report("pair known",*early)
report("common",lo,hi)
report("gain",early[0]-hi,early[1]-lo)
cut=F(".8277")
margin=min(early[0]-F(".0003")-cut,cut-hi-F(".0001"))
check(margin>F(".0022") and 2*800000*margin**2>7)
print("PASS balanced score")
