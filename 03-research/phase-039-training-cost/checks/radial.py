"""FGU3–7. Exact rational comparisons, including outward chi-square bounds."""
from fractions import Fraction as F
from math import isqrt

def check(test):
    if not test:
        raise ArithmeticError("radial comparison")

def root(x):
    n=10**24
    y=isqrt(int(x*n*n))
    check(y*y<=x*n*n<(y+1)**2)
    return F(y,n),F(y+1,n)

def atan(q):
    terms=[F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(20)]
    return sum(terms),sum(terms[:-1])

a,A=atan(5)
c,C=atan(239)
pi,Pi=16*a-4*C,16*A-4*c
check(3<pi<Pi<4)

def series(x,df=False):
    # Taylor at zero for exp(-x) or its integral against u^4 at x*u^2.
    check(0<x<32)
    t=F(1)
    v=F(0)
    for n in range(122):
        v+=t/(2*n+5) if df else t
        if n==120:
            hi=v
        t*=-x/(n+1)
    check(0<v<hi)
    return v,hi

def Q5(t):
    lo,hi=series(t/2,True)
    a=1-hi*t*t*root(2*t/pi)[1]/3
    b=1-lo*t*t*root(2*t/Pi)[0]/3
    check(0<a<b<1 and b-a<F('1e-18'))
    return a,b

def report(key,L,H):
    n=10**9
    print(key,(L*n).__floor__(),(H*n).__ceil__(),"units 1e-9")

h,s,e,u,R,T,rho=map(F,(".00042",".000020",".00005",".421","1.605","3",".782"))
a0,r0=F(".05080"),F(".122")
check(h*h*T*T<s and F(".712")*h*R+s<=F(".0005"))
check(F(".08")*F(".6387")-F("2.10")*e-2*h*R*F("1.05")*r0-F(".0000021")>a0)
check(F(".04993")*(u*r0)**4>a0**5)
check(F(5,16)*(e*(1+s)*u)**5<(rho*h*a0)**5)
N=79000000
b,q,k,delta,z,w=map(F,("5.5","3",".01180","1.5",".094",".5"))
M=4*N*h*h
c=s/(4*h*h)
j=b+(M+delta)/5
check(h*h<z*z*s and T*z<1 and q*z*z<2*(1-T*z)**2)
check(k/(1+k*T*T)*(c/(1+k*T*T)-q/(2*(1-T*z)))>F(1,4))
check(R<T-w and j*rho*rho>4 and b>2*q*k*M)
factor=1/(b*(j*rho*rho-4))
ratio=b/(b-2*q*k*M)
exp=series(1+q*delta)
curv=[factor*exp[i]*ratio**2*root(ratio)[i]/q for i in (0,1)]
edge=[factor*(30/w**2+24/((T-w)*w))*v for v in Q5(b*(T-w)**2)]
tail=Q5(j*rho**2)
limit=[F(".05")+F(".95")*v for v in Q5(b*R**2)]
floor=[tail[i]-curv[1-i]-edge[1-i] for i in (0,1)]
for key,x in zip(("tail","charge","cutoff","failure bound","allowed"),(tail,curv,edge,floor,limit)):
    report(key,*x)
check(floor[0]>limit[1]+F(".0006"))
print("excluded through",N)

# Two rows, two masks, first-row relaxation. V5^2/(4 V10) = 128/(15 pi).
check(F(".792")*h*F("1.55")+2*s>F(".0005"))
check(F(128,15)/Pi*(e*u/(h*F(".04993")))**10>F("1.05")**10)
def Q10(t):
    x=t/2
    p=1+x+x*x/2+x**3/6+x**4/24
    return tuple(p*v**16 for v in series(x/16))
offset=8*60000000*h*h/10
gap=max(Q10((F(i,10)+offset)*F("1.05")**2)[1]-
        (F(".95")*Q10(F(i+1,10)*F("1.55")**2)[0] if i<200 else 0)
        for i in range(201))-F(".05")
check(gap<0)
print("ten-coordinate relaxed gap at 60000000 below",int(gap*10**9),"units 1e-9")
print("PASS")
