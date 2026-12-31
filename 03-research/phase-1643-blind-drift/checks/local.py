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
for j in (65,70,72,73,74,75,80,85,90,95):
    l=F(j,100)
    P=n*l**8
    Q=n*t**8
    A=((t/l)**4-1)/2
    B=((t+l)**2/(4*t*l))**4-1
    assert B<1
    cost=1920*(1+A)+V*(P+Q)+3*c*c*A*B*Q
    slack=2*(1920+V*P)-cost
    L=(1-eps)*v*v/(v+s**4*P*C/128)
    J=1920*V/(1920+V*P)+64*eps
    print(j,slack*1000//1,-(-J*10**12//1),L*10**12//1,(L-J)*10**12//1 if slack>=0 else "inconclusive")
# Conditional survival rule, pair-balanced powers.
A0=1920/V
B0=128*v/(s**4*C)
for j in (40,50,60,70,75,90):
    P=n*F(j,100)**8
    # Common actual variance and plug-in loss
    gap=P*(v*(B0-A0)/((A0+n)*(B0+n))-(V-v)/A0)-V*n/A0**2-65*eps
    print("paired",j,gap*10**12//1)
