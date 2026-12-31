from fractions import Fraction as F
from math import factorial
def trig(x,j):
    def part(n):
        return sum((-1)**i*x**(2*i+j)/factorial(2*i+j) for i in range(n))
    return part(16),part(17)
def bounds(x):
    l,u=trig(2*x,0)
    lo,hi=(1+l)/2,(1+u)/2
    def a(r):
        return (2+4*r+6*r*r)/(1+3*r)**2
    def h(r):
        return (1-r)*(1+2*r)/(1+3*r)
    s,t=trig(2*x,1)
    return (x+F(5,4))*a(hi)*s-h(lo),(x+F(5,4))*a(lo)*t-h(hi),h(hi),h(lo),lo,hi
def poly(r):
    return 18*r**4+9*r**3-7*r*r+5*r-1
assert 14**2<4*5*27
l,u=F(13,10),F(157,100)
assert bounds(l)[0]>0 and bounds(u)[1]<0 and poly(bounds(l)[5])<0
for _ in range(30):
    x=(l+u)/2
    a,b,*_=bounds(x)
    if a>0: l=x
    else:
        assert b<0
        u=x
p=bounds(l)[2]/(u+F(5,4))
q=bounds(u)[3]/(l+F(5,4))
for label,x,y in [('angle',l,u),('rate',p,q),('persistence',bounds(u)[4],bounds(l)[5]),('relative gain',p*(F(5,4)+F(31415926,20000000))-1,q*(F(5,4)+F(31415927,20000000))-1)]:
    print(label,int(x*10**8),int(y*10**8)+1,'units 1e-8')
def atan(x,n):
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))
pi0=16*atan(F(1,5),8)-4*atan(F(1,239),9)
pi1=16*atan(F(1,5),9)-4*atan(F(1,239),8)
assert F(31415926,10**7)<pi0<pi1<F(31415927,10**7)
x=F(1477,1000)
N=100000
n=1+int((N-1)/(x+F(5,4)))
n0=1+int((N-1)/(pi0/2+F(5,4)))
assert n0==1+int((N-1)/(pi1/2+F(5,4)))
eff=1+(n-1)*bounds(x)[2]
assert eff>n0
print('counts',n,n0,'partial effective floor',int(eff),'all schedule effective ceiling',int(1+(N-1)*q)+1)
