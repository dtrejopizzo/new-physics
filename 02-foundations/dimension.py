"""Exact finite checks of GMD1-5 for the two simplex quadratures."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt

def check(value):
    if not value:
        raise ArithmeticError("simplex memory")

def test(n,k,a,b):
    # Represent the n-1 real tangent directions redundantly as 1-perp.
    d=n-1
    vertices=[[F(i==j)-F(1,n) for i in range(n)] for j in range(n)]
    C=(a*a+b*b)*d+2*a*b*n*F(k-1,k)
    flags=list(combinations(range(n),k))
    g=[[F(0)]*n for _ in range(n)]
    axial=[F(0)]*n
    for J in flags:
        rows=[vertices[j] for j in J]
        mu=[sum(col)/k for col in zip(*rows)]
        # K on the tangent span, dropping sqrt(d/C)*sqrt(n/k)*sqrt(flag weight).
        x=[[(a+b)*t-b*m for t,m in zip(row,mu)] for row in rows]
        y=[[-b*m for m in mu] for _ in rows]
        v=[[sum(col)/k for col in zip(*part)] for part in (x,y)]
        for i in range(n):
            axial[i]+=mu[i]
            check(v[0][i]==a*mu[i] and v[1][i]==-b*mu[i])
            for j in range(n):
                real=sum(r[i]*r[j] for r in x+y)
                imag=sum(r[i]*s[j]-s[i]*r[j] for r,s in zip(x,y))
                check(not imag)
                g[i][j]+=real
        # Real component on arm one, minus imaginary on arm two after P-i(I-P).
        dot=sum(t*(a*r+b*(r-mx-my)) for row,X in zip(rows,x)
                for t,r,mx,my in zip(row,X,*v))
        check(dot*F(n,k)==C)
    check(not any(axial))
    check([[z*F(d*n,k)/(C*len(flags)) for z in row] for row in g]==vertices)
    return C,len(flags)

def floor_root(x):
    n=isqrt(int(10**18*x))
    check(n*n<=10**18*x<(n+1)**2)
    return n

for n in (2,3,5,6):
    for k in range(1,n+1):
        for a,b in ((1,0),(0,1),(3,2),(1,1)):
            C,f=test(n,k,a,b)
        if n==5:
            check(C==18-F(10,k))
            print("k",k,"flags",f,"equal-weight floor x1e9",floor_root(16*C)-8*10**9)

check(floor_root(16*F(31,2))-8*10**9==7748015748)
check((F("7.748015749")+8)**2>248)
check(F(".984250984")**2<F(31,32)<F(".984250985")**2)
N=90000
cut=F("7.858")
bias=(16*2*F("1.415")*F(5,4)+2)/10000
gap=F(".104")
check(bias==F(".00586"))
check(F("7.748015749")+bias+gap<cut<16*F(".998")-8-bias-gap)
t=S=F(1)
for i in range(1,51):
    t*=2*N*gap**2/(202*i)
    S+=t
check(F(1)/S<F(".000066") and 18*N==1620000)
print("threshold 7.858, trials",18*N,"one-sided error below .000066")
print("PASS")
