from fractions import Fraction as F
from math import factorial,isqrt

def expminus(x):
    assert x>=0
    return 1/sum(x**i/factorial(i) for i in range(24))
def up(x):
    return F(isqrt(int(x*10**16))+1,10**8)
def ppm(x):
    return -(-x*10**6//1)
N=100000
lo,hi,d=F('.032'),F('.036'),F('.002')
pi=F(22,7)
assert expminus(F(7,2))<lo and hi<F(1,3)
assert 3*pi/4+F(1,2)<70
B=1-(pi/2-1+F(1,4))/20
J=1-(pi/2+F(1,4)+pi/4-F(1,2)+F(1,4))/20
G=lo*B**2*J*F('.90')*(1-F('.02')**2/2)
V=2*(hi+d)+2*(hi*hi+2*hi*d+d)
passive=(2-F(1155,1000))*(1-N*hi**4/2)
assert F(1155,1000)**2>F(4,3)
print('pilot gain lower ppm',int(G*10**6),'vote second moment upper ppm',ppm(V))
print('passive lower ppm',int(passive*10**6))
def bound(m,k):
    n=(N-2*m)//(2*k)
    assert 2*m+2*n*k<=N
    def risk(g):
        if not g:return F(2)
        bias=up(F(2))*F('.02')
        raw=2*V/(n*g*g)+bias**2
        gap=g*(1-bias)
        left=expminus(n*gap**2/(2*(V+gap)))
        # nearest unit projection; additional allowance for angular error
        return min(F(2),(up(2*raw+4*left)+up(F(40,12*k*k)))**2)
    good=risk(G)
    worst=good
    for i in range(100):
        a,b=G*i/100,G*(i+1)/100
        gap=G-b
        prob=expminus(m*gap**2/(2*(2*V+3*gap/3)))
        worst=max(worst,good+prob*(risk(a)-good))
    print('per pilot, bins, per quadrature, total, good-arm upper ppm, selected upper ppm',m,k,n,2*m+2*n*k,ppm(good),ppm(worst))
for m,k in [(10000,8),(15000,8),(10000,10),(12500,10),(8000,7)]:
    bound(m,k)
