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
pi=F(22,7)
rho=F('.105')
gamma=F('1.01')
ramp=F('.02')
T=8
L=6
d=F('.002')
assert L+(3*pi/4+F(1,2))/40<T
B=1-(pi/2-1+F(1,4))/39
J=1-(pi/2+F(1,4)+pi/4-F(1,2)+F(1,4))/39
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
    return ppm(worst)
def emlo(x):
    assert 0<=x<4
    return 1/(sum(x**i/factorial(i) for i in range(24))+x**24/factorial(24)/(1-x/25))
def sc(v):
    assert 0<=v<4
    a=sum(v**i/factorial(2*i+1) for i in range(10))
    return a,a+v**10/factorial(21)/(1-v/(22*23))
D=(3*pi/4+F(1,2))/40
assert F(1155,1000)**2>F(4,3)
print('memory rate percent | survival floor, cap, passive risk floor, active risk cap (ppm)')
for i in range(15):
    a,b=F(i,100),F(i+1,100)
    l,h=1-b,gamma-a
    yl=rho*L*emlo(h*L/4)*sc(((l/4)**2-rho**2)*L**2)[0]-rho*ramp
    yh=rho*L*expminus(l*L/4)*sc(((h/4)**2-rho**2)*L**2)[1]+rho*ramp
    assert yl>0
    lo=F(int(emlo(b*T+h*D)*yl**2*10**7),10**7)
    hi=F(ppm(expminus(a*T)*yh**2),10**6)
    p=F(ppm(expminus(F(T))+expminus(a*T)*4*rho**2/l**2),10**6)
    G=lo*B**2*J*F('.90')*(1-F('.02')**2/2)
    V=2*(hi+d)+2*(hi*hi+2*hi*d+d)
    passive=(2-F(1155,1000))*(1-N*p**4/2)
    print(i,i+1,int(lo*10**6),ppm(hi),int(passive*10**6),bound(10000,8))
print('pooled survival refinement for memory rate [0,.10]')
risks=[]
for j in range(16,38):
    lo,hi=F(j,1000),F(j+1,1000)
    G=lo*B**2*J*F('.90')*(1-F('.02')**2/2)
    V=2*(hi+d)+2*(hi*hi+2*hi*d+d)
    risks.append(bound(10000,8))
print('maximum active risk upper ppm',max(risks))
