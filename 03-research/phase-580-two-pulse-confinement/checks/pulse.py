from fractions import Fraction as F
from math import factorial
K=50000
R0=10**16
R=4*10**16
n=384
D=2*10**12+2*10**6
pi=F(22,7)
def tail(B,L):
    r=F(n,B+63*10**14)
    assert D*(F(2*K,32)+r/64)<63*10**14
    assert (1+F(2*n,K)*r)**n<2
    return 2*3**n*factorial(n)/(r*L)**n
J=2*K+1
cost=1000*pi+D*(16+F(J**2,64)+F(6*J,64*R))
f=pi/2*tail(10**15,R0)
a=cost*pi/2*tail(10**15,R)
b=pi/2*cost*tail(2*R0,R)
delta=pi*F(20*n,K*R0)+b+pi*f
leak=512*3**5*factorial(19)*(F(40*10**12,5*10**14*7))**19
slack=2*(delta+leak)
c=pi/2*F(23*10**7+2*10**6,5*10**14)
assert F(132,K)<F(12,1000)
assert 2*c+a+pi*f<F(2,10**6)
assert F(424,10**6)**2+c*c+F(31,10**8)<F(5,10**7)
print('additional soundness slack in trillionths below',int(slack*10**12)+1)
assert slack<F(1,10**10)
assert max(a,b,f)<F(1,10**20)
