from fractions import Fraction as F
N,R,b,d,e=40000,F(3,20),F(3,100),F(1,5),F(98,100)
L=9/(1/(1-R**2)+2*(4*b*b+d*d/4)+42/(N*R**2))
q=e*F(99,100)
r=e/(2-e)
top=(1+2*r)/3
pi=F(22,7)
x=48*F(314,100)*F(3,1000)
assert (x-x**3/6)*F(92,100)>F(2,5)
assert 48*pi*F(6,1000)<1
from math import factorial
for n in (192,256,384):
    bad=4/sum((n*F(2,25))**k/factorial(k) for k in range(70))
    M=N-4*n
    h,z,w,g=20,9,18,5
    t=F(2*h,1000)
    low=((top-r*d*d/3)*(1-3*t*t)-4*r*F(w,1000)/9)*(1-F(z,1000))
    c=(low+top)/2
    def bound(m):
        x=pi*F(g,1000)
        return ((m-1)*(2*x/m)**2/2+((m-1)*(2*x/m)**3+(6*x+2*x/m)**3)/(6*m))
    for drift in (0,10,50,100):
        tv=2*R*(max(map(bound,(2,3,4)))+7*pi*F(drift,10**6))
        U=F(N,M)*2*(3+R**2*top**2+t*t+4*tv)/(c*c*q*q)
        B=200*(R*(top-c)+4*tv)/c
        risk=U+B*B+4*N*R*R*bad
        print(n,M,drift,'bad ppt upper',int(bad*10**12)+1,'savings ppm floor',(1-risk/L)*10**6//1)
        if n==192 and drift==10: assert risk<L*F(93,100)
assert 4*(4*(F(1,5)-F(1,375))-F(1,239))>F(314,100)
