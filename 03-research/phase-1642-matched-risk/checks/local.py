from fractions import Fraction as F
from math import factorial
n=25000
t=F(19,20)
g=F(726,3125)
r=(F(1,9*134**9)+F(1,2**80))*19/1249
U=1920/(n*t**8)+16*r*(182/t**8)**2/n+2*32**2*(182/t**8)**2*16**16*r**16
defect=F(7,3)**9/sum(F(20**i,factorial(i)) for i in range(61))
print("defect upper ppb",-(-defect*10**9//1))
for j in (5,10,12,14,15,16,18,20,24):
    c=F(j,100)
    s=c/20
    assert 2*7**2*s*s<=c*c/4 and 4*c<=1
    alpha=c+7*s
    C=15+(F(9,4)*c*c+F(73,4)*s*s)/(1-alpha**2)-g*(1-alpha)**2/(1+alpha)
    V=15*s*s
    v=V*(1-defect)
    L=(1-16*n*r)*v*v/(v+s**4*n*t**8*C/128)
    J=U*V/(U+V)
    print(j,-(-C*10**6//1),-(-J*10**12//1),L*10**12//1,(L-J)*10**12//1)
