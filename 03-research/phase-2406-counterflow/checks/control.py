from fractions import Fraction as F
from math import factorial
D=1024
assert len({i+(D-i) for i in range(D+1)})==1
assert len({i+F(1001,1000)*(D-i) for i in range(D+1)})==D+1
pi=F(22,7)
T=257*2+2
cost=513*pi*F(3,2048)
assert cost<F('2.37') and 20+4*pi*pi+pi*F(3,4)+cost<70 and 70+cost<78
l=F(518*70,700000)
r=l+F(T*78,700000)
e=8*3*4*513*pi*l*r/1024**2+32*T*F(2,10**7)+16*T*F(1,10**7)+64*F(5,10**6)
assert e<F('.0064')
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(70))
assert F(1,2)+F(1,48)/(1-F(1,80))<F('.522')
assert 512-280*pi*F('.522')>50
assert 15000*(tail(F('16.8'))+tail(F(50)))<F('.001')
print('decoder time',T,'score error upper in millionths',-(-e*10**6//1))
print('tilted monitor risk > .999, protected conditional risk < .026')
