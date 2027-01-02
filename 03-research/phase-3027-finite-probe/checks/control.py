from fractions import Fraction as F
from math import factorial
def ex(x):
    return sum(x**j/factorial(j) for j in range(41))
w=F('.541')
T=110000
M=34000
assert F('.0061')*(T*332/ F(7)+T)<M and 332**2>T
assert F('.006')/F('.994')<F('.0061')
p=F('3.144')
h=F('.015')
tau=F(3,10**7)
def bound(a):
    j=4*(a*p)**2/h
    var=w*(128*(a*p)**2+16*(a*p)**4)/h**3+4*M*j
    b=1
    while b*b<var: b+=1
    return w*j+b
A=tau*bound(1)
B=tau*bound(2)
edge=4*h*w
d=1/ex(F('1.08'))+edge+w/1000+A
assert A>2*w/1000
cost=(edge+2*w/1000+A+B+4*A)/2
print('ppm upper A B direct cost',*(v*10**6//1+1 for v in (A,B,d,cost)))
n,m=27500,22500
for k in (2,6):
    g=(1-k*cost)*F('.997')**2*F('.98')**2*F('.707')
    assert g>0
    high=(F(2,n)+F(2,m))/(3*g/4)**2+4/ex(m*g*g/64)
    v=d**(2*k)
    low=4/(24+200000*v/(1-v))
    if 50000*v<1:
        low=max(low,1-50000*v)
    assert low>high*(F('1.16') if k==2 else 393)
    print('rings',k,'gain lower ppm',g*10**6//1,'signal lower ppm',low*10**6//1,'joint upper ppm',high*10**6//1+1,'ratio lower hundredths',100*low//high)
E=F(238,10**13)
ev=F(1602176634,10**28)
kb=F(1380649,10**29)
assert 108000<kb*F('.03')/(E*ev)<110000
def time_ps(pi):
    return F(662607015,10**42)*tau*10**12/(2*pi*E*ev)
assert 8<time_ps(F(22,7))<time_ps(F('3.14'))<9
assert 2*p*E/tau<F('.0005')
assert 2*p*p*E/tau/time_ps(F(22,7))<F('.0002')
