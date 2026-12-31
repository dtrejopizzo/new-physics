from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
pi=F(22,7)
d=F(9,4)
beta=1/d
j=F(1,500)
def radius(L):
    return 1/(1-(pi*L)**2/6)
def certify(R,m):
    p=F(314,100)
    h=F(1,R-2)
    tail=(h+5*h*h/(p*beta))/(beta*p*p)+j*j
    n=15000-m
    mu=50000*F(8,10)**2*(1-tail)/2
    assert (mu-15000)**2/(2*mu)>12 and mu>15000
    def rms(f,base,energy=False,N=n):
        B=base*radius(f/12)
        if energy: B*=radius(F(1,8))
        bias=(tail*(B+1)+base*2*pi*pi*f*f*j*j)/(1-tail)
        if energy: bias+=2*B/F(1000)
        return up(B*B/N+bias*bias)
    a=rms(1+beta/2,2*pi,True)
    s=rms(F(1),up(F(2)))
    w=rms(2+beta/2,F(2))
    et=2*rms(beta/4,4*up(F(2))/3,N=m)
    ee=2*pi*up((F(1,8)/(1-tail)+F(1,1000))/m+
               (tail*F(9,8)/(1-tail)+F(2,1000))**2)
    base=up(F(1,n)+2*(a*a+(a+s)**2+w*w))
    risk=(base+up((et+ee)**2+et*et/2))**2+2/F(27,10)**12
    return risk,base,et,ee
for r in [32,48,64,96,128,256]:
    print(r,*[-(-q*10**6//1) for q in certify(r,5000)])
assert certify(48,5000)[0] < F(106,1000)
assert certify(64,5000)[0] < F(88,1000)
# Test relative energy shifts, including both endpoints, in units of beta.
for k in range(-32,33):
    shift=F(k,256)
    ticks=[(F(i,8),F(i+1,8)) for i in range(-1,9)]
    mass=[max(0,min(hi,1+shift)-max(lo,shift)) for lo,hi in ticks]
    assert sum(mass)==1 and mass[-1]-mass[0]==shift
    folded=mass[1:-1]
    folded[0]+=mass[-1]
    folded[-1]+=mass[0]
    assert folded==[F(1,8)]*8
print('65 edge and folding checks passed')
