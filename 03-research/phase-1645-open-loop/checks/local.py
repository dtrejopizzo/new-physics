from fractions import Fraction as F
from math import factorial
n=25000
t=F(19,20)
g=F(726,3125)
r=(F(1,9*134**9)+F(1,2**80))*19/1249
defect=F(7,3)**9/sum(F(20**i,factorial(i)) for i in range(61))
print("defect upper ppb",-(-defect*10**9//1))
c=F(16,100)
s=c/20
alpha=c+7*s
C=15+(F(9,4)*c*c+F(73,4)*s*s)/(1-alpha**2)-g*(1-alpha)**2/(1+alpha)
V=15*s*s
v=V*(1-defect)
eps=16*n*r
from itertools import product
for y in product(range(2),repeat=4):
    i,j,k,m=y
    d=i+m-j-k
    assert i+1-j+1-k+m==2+d
    if d:
        assert sorted((a*d)%3 for a in range(3))==[0,1,2]
print("both harmonics OK")
l=F(80,100)
P=n*l**8
Q=n*t**8
A=((t/l)**4-1)/2
B=((t+l)**2/(4*t*l))**4-1
L=(1-eps)*v*v/(v+s**4*P*C/128)
k=V/(1920+V*P)
for ratio in (100000,200000,300000,400000,500000,1000000):
    jump=F(30,ratio)
    e=jump+F(63,16)*F(5,1000)**2+F(8,100000)
    b=F(2415,1000)*e
    assert B+2*b<=1
    slack=2*(1-b)*(1920+V*P)-V*(1-b)**2*(P+Q)-1920*(1+A+jump*(t/l)**4)-3*c*c*Q*(A*B+2*A*b+2*b*b)
    assert slack>=0
    J=V*(1-k*(1-b)*P)**2+3*c*c*(k*b*P)**2+1920*k*k*P+64*eps
    print(ratio,-(-e*10**9//1),-(-J*10**12//1),L*10**12//1,(L-J)*10**12//1)
