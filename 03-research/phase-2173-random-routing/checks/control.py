from fractions import Fraction as F
from math import isqrt, factorial
N=40000
n=N//2
R=F(15,100)
e=F(98,100)
q=e*F(99,100)
l=F(47,100)
u=1-l
G=F(498,1000)
def root(x):
    return F(isqrt(x*10**30//1)+1,10**15)
m=2200
lo,hi=F(625,1000),F(70,100)
h=F(65,100)
c=F(665,1000)*e
def bound(tol):
    low,high=e-tol,e+tol
    best=0
    for i in range(60):
        L=l+F(i,1000)
        U=L+F(1,1000)
        v=(1-low)**2
        disc=min(2*x*(1-x) for x in (L*low,U*high))
        # ratio (1-p)/(1-p eta + p v / eta)
        r0=lo*(1-U)/(1-U*low+U*v/low)/c
        r1=hi*(1-L)/(1-L*high)/c
        d=max(1-r0,r1-1)
        var=u**4*F(17,10)/(2*q*q*c*c*disc)*(1+3/(m*disc))
        b1=2*u*max(1,r1)*root(1/(8*e*e))
        b2=(u*u*d+2*u*max(1,r1)*U*tol/e+tol*U*(1+U)/e)*root(m)
        real=max(G-(F(1,2)+2*max(0,L-F(1,2),F(1,2)-U)**2-U*U/50),
                 max(p*p+(1-p)**2 for p in (L,U))-G)+tol*U*(2*U+F(1,50))/e
        sg2=var+(b1*b1+b2*b2+b1*b2)/25+m*real**2+m*(1-disc)**50
        S=max(1-4*x/e+(2*x+2*x*x)/e**2 for x in (L*low,U*high))
        T=(1-h)*S+F(4,3)*hi*(1-2*low/e+low/e**2)/2
        A=(max(p*p+(1-p)**2 for p in (L,U))*F(155,100)**2-2*L*L*high*(1-high)*F(22,10))*(1-h)+(1+4*hi/3-h)*(F(45,100)**2+(1-low)*F(22,10))/2
        ax=max(F(18,10000)+F(22,10)*U*U*v,F(55,100)*max((1-2*x)**2 for x in (L*low,U*high))-F(18,10000))
        risk=F(N,N-2*m)*2*(A+2*T/G**2)/q**2+N*R**2*max(sg2/(m*G**2),ax**2)
        best=max(best,risk)
    return best
for ppm in (0,100,250,500,1000):
    r=bound(F(ppm,10**6))
    print(ppm,int(r*10**6)+1,(1-r/F(578,100))*10**6//1)
    if ppm==250:assert r<F(57712,10000)
# Fixed mismatch +/- .01, tests of common shifts +/- .0003.
Ncal=20000
a=F(9697,10000)
b=F(9903,10000)
gap=F(6,10000)
sq=Ncal*gap**2/4*(1/a+1/(1-b))
assert sq<F(1,4)
print('calibration success ppm upper',int((1+root(sq))*500000)+1)
ov=(1-sq/4)**10
print('100000 calibration success ppm upper',int((1+root(1-ov*ov))*500000)+1)
assert 1-ov*ov<F(81,100)
