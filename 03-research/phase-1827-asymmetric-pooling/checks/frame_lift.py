"""Exact tensor quadratic Bernstein certificate."""
from fractions import Fraction as F
from itertools import product
grid=list(product(range(3),repeat=3))
def poly(t,f,x,a,ext,axis):
    w=min(t,2-t)**2 if ext else F(0)
    h=(t*t+w)/2
    e=t-h
    A=F(13,10)*t-F(3,10)*h+2*w
    B=F(13,10)*t-F(3,10)*h-w/2
    b=F(4,5)
    off=2*b*t-b*b*B
    L=(2*a*t-a*a*A+off)/2 if axis else off
    D=(a*a*w+(b-a)**2*t*t)/4*(x/3+13*x*x/15)
    cost=b*b*e*(17*x/60+47*x*x/50)+D
    s=1-f/3
    return (2*x*x+(1-x*x)*(s*s*L+4*f/3-2*f*f/9)
            -8*f*(1-f)/45-s*s*cost-3*e*x*x/50-2*(t+f)/3)
from math import comb
def coeff(values):
    n=len(values)-1
    m=[[F(comb(n,j)*i**j*(n-i)**(n-j),n**n) for j in range(n+1)]+[v] for i,v in enumerate(values)]
    for j in range(n+1):
        r=m[j]
        r[:]=[v/r[j] for v in r]
        for i in range(n+1):
            if i!=j:m[i]=[v-m[i][j]*w for v,w in zip(m[i],r)]
    return [r[-1] for r in m]
for axis in (0,1):
    for l,r in [(0,1),(1,10),(10,100)]:
        data=[coeff([poly(F(3*i,40),F(12-3*i,40),F(l*2+(r-l)*j,200),F(11,20),1,axis)
              for i in range(5)]) for j in range(3)]
        margin=min(min(coeff(row)) for row in zip(*data))
        assert margin>F(1,50)
        print(axis,l,r,margin)
g=F(4,15)
eta=F(4,5)
gap=g/50
T=F(3,10)
for L,ratio in [(10,F(18,25)),(4,F(1))]:
    donor=g*F(16,25)/ratio
    assert donor>=F(4,9)*g*g/F(8,9)/ratio
    assert 5*donor<F(11,10)**2
    raw=(eta+F(11,10)*T)**2+10*donor*(T-T*T)
    for split in (False,True):
        price=(10 if split else 15)*L*L*raw
        d=(gap if split else (gap/(2*eta))**2)/price
        print("inverse",L,"split",split,"strict upper endpoint",d/(1+d))
        assert d/(1+d) > {(10,False):F(4,10**9),(4,False):F(2,10**8),
                           (10,True):F(3,10**6),(4,True):F(2,10**5)}[L,split]
