"""Exact arithmetic for the joint simulation and the crossed-pulse converse."""
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

lib=run_path(str(Path(__file__).with_name("shift-games.py")))
E,C,check,report=[lib[k] for k in ("early","c","check","report")]
n=8
b=C[1]-F(1,2)
g=E[0]-C[1]
K=n*b/g-(n-2)
check(K>4)

def bracket(poly):
    low,high=F(0),F(1,2)
    check(poly(low)<0<poly(high))
    for i in range(80):
        m=(low+high)/2
        if poly(m)<0:
            low=m
        else:
            high=m
    return low,high

x,y=bracket(lambda u: K*u*(1-u)-1)
check(K*x*(1-x)<1 and K*y*(1-y)>=1)
# Direct check using the rational lower endpoint as the simulator.
r=1+2*(n-1)*x*x
t=(2*x+(n-2)*x*x)/r
alpha=n*x*x/r
check(1-t-alpha>0 and t/(1-alpha)<F(1,2))
z=(t-alpha*b/g)/(1-t-alpha)
bound=(F(1,2)+z)/(1+z)
check(bound>F(".50931364") and bound<=(1+y)/2)
report("half threshold lower certificate",bound)
v=F(".02")
u,w=bracket(lambda j: 2*j+(n-2)*(1-v)*j*j-v)
cap=n*b*w*w/(1+(n-2)*w*w)
check(cap<F(".00009332"))
report("excess ceiling at .02",cap)
# Check support eigenvector equations and marginal populations at a rational x.
h=(1/x-2*(n-1)*x+n-2)/n
lam=2*(n-1)*x
check(h>0 and 1+(n-2-n*h)*x==lam*x)
check(t-h*alpha==lam/(2*(n-1)))
check(1-alpha+alpha/n==(1+(n-1)*x*x)/r)
print("PASS symmetric simulator")
