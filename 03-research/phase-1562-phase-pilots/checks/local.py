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
M=4000
n=N-M
b=F(89,100)
# use the same b in both terms
pilot=(((b+F(1,1000))/b)**2-1)**2+(8*(b+F(1,1000))**2/M+F(16,M*M))/b**4
assert n*(F(2,3)*F(9,10)*F(998,1000)-F(58,100))**2>32
assert c[3]<F(2,5) and a**4/24+1<3
assert F(43055,10**6)*N/n<F(22,100)**2
pilot+=2*F(22,100)*(((b+F(1,1000))/b)**2-1)
for dt in (F(0),F(2,10**6),F(5,10**6)):
    R=rem*moment(8)/B**8+dt**2*moment(2)/2+dt*(F(2,5)*moment(4)/B**3+3*(20*moment(4)+moment(6)/20)/(2*B**4))
    s=(1-r)*(1-c[6]*moment(6)/B**6)
    d=1-(s-R)**2
    P=4*N*(10*(d/(1-d)+2*R/(s-R))+18*F(1,10**13))
    U=F(43055,10**6)*N/n+pilot+P
    L=F(98307,10**6)-P
    print(int(dt*10**6),-(-pilot*10**6//1),-(-P*10**6//1),-(-U*10**6//1),int(L*10**6),int((1-U/L)*10**6))
    assert U<L
