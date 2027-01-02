from fractions import Fraction as F
from math import comb,factorial
def atan(q):
    s=sum(F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(16))
    return s,s+F(1,33*q**33)
a,b=atan(5)
c,d=atan(239)
lo,hi=F(314159265358979,10**14),F(314159265358980,10**14)
assert lo<16*a-4*d<16*b-4*c<hi
def exp40(x):
    return sum(x**i/factorial(i) for i in range(41))
r=F(5354916555247,10**10)
s=r+F(1,10**10)
assert r<exp40(2*lo)<exp40(2*hi)+2*F(7**41,factorial(41))<s
mom=[1,0,F(1,12),0,F(7,240),0,F(31,1344)]
def avg(k):
    return sum(F(comb(k,j)*mom[j],k-j+1) for j in range(k+1))
def bound(upper):
    A,B=(2*hi*r/(r-1)**2,1/(s-1)) if upper else (2*lo*s/(s-1)**2,1/(r-1))
    def m(k):return A*avg(k)-B*mom[k]
    return [F(30,4)*(m(j+4)+m(j+2)/2+m(j)/16) for j in range(3)]
l,h=bound(False),bound(True)
assert all(0<x<y for x,y in zip(l,h))
bl,bh=F(14158539,10**10),F(14158540,10**10)
assert bl<F(28,9)*(l[0]*l[2]-h[1]**2)<F(28,9)*(h[0]*h[2]-l[1]**2)<bh
assert (1-bl)**3251<F(1,100)<(1-bh)**3250
delta=F(15,10000)
assert 100000*5*4*80*delta**3<F(3,5)
print("vacancy bracket",bl,bh,"first count threshold 3251")
