from fractions import Fraction as F
from math import comb,factorial
pi=F(22,7)
def moment(n):
    return sum(comb(8,j)**2*((2*j-8)*pi)**n for j in range(9))/comb(16,8)
# D(s) and exp(a s) match through quadratic order.
# compensated transfer coefficients c_n, absolute majorants
l,h=F(1414213,10**6),F(1414214,10**6)
assert l*l<2<h*h
u,a=F(2613125,10**6),F(2613127,10**6)
assert u*u<4+2*l<4+2*h<a*a
D=[(1,1),(u,a),(2+l,2+h),(u,a),(1,1)]
C=[(1,1),(0,0),(0,0)]
for n in range(3,8):
    terms=[[v*w for v in D[j] for w in C[n-j]] for j in range(1,5) if j<=n]
    C.append((u**n/factorial(n)-sum(map(max,terms)),a**n/factorial(n)-sum(map(min,terms))))
c=[max(abs(x),abs(y)) for x,y in C]
rem=a**8/factorial(8)+sum(D[j][1]*c[k] for j in range(5) for k in range(8) if j+k>=8)
assert rem<6 and c[6]<F(7,100)
N=100000
r=F(1,10**10)
B=400
dt=F(2,10**6)
R=rem*moment(8)/B**8+dt**2*moment(2)/2+dt*(F(2,5)*moment(4)/B**3+3*(20*moment(4)+moment(6)/20)/(2*B**4))
s=(1-r)*(1-c[6]*moment(6)/B**6)
d=1-(s-R)**2
P=4*N*(10*(d/(1-d)+2*R/(s-R))+18*F(1,10**13))
b=F(89,100)
beta=(F(891,1000)/b)**2
g=F(101,1000)**2
l=F(99,1000)**2*F(9702,10000)
m=(g+l)/2
G=beta*g/m
V=F(9042,10**6)
D=F(58,100)+F(42,100)*F(4,100)
for J in (50,100,200):
    M=10000//J
    n=90000
    assert n*(F(2,3)*F(9,10)*F(998,1000)-F(58,100))**2>30
    v=16*F(891,1000)**2/b**4/M
    noise=16*V*(beta**2+v)/(n*m*m*D**2)
    pilot=(g/m)**2*v/(J*D)
    for delta in (F(1,5),F(2,5)):
        drift=G**2*delta**2/(J*D)
        bias=(G-1+G*delta**2/2)**2
        U=noise+pilot+drift+bias+F(1,10**12)+P
        L=F(98307,10**6)-P
        print(J,M,int(100*delta),-(-U*10**6//1),int(L*10**6),int((1-U/L)*10**6))
        assert U<L
assert 4/F(27,10)**30<F(1,10**12)
assert 2-G<=(F(889,1000)/b)**2*l/m
assert c[3]<F(2,5) and a**4/24+1<3 and P<F(3619,10**6)
