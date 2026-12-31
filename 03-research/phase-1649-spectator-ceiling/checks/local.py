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
def root(p):
    if len(p)==1: return F(0),F(0)
    lo,hi=F(0),F(1)
    for _ in range(90):
        x=(lo+hi)/2
        a=F(0)
        for k,u in enumerate(p,1):
            a+=1/u
            h=(1+x*a)/k
            if k==len(p) or h<=x/p[k]: break
        y=[max(F(0),h-x/u) for u in p]
        assert sum(y)==1
        if sum(u/(x+u*w) for u,w in zip(p,y))>1: lo=x
        else: hi=x
    return lo,hi
for d in (1,2,3,8):
    lo,hi=root([F(1,d)]*d)
    assert lo<=1-F(1,d*d)<=hi
for p in ([F(9,10),F(1,10)],[F(1,2),F(1,3),F(1,6)],[1-eps,eps]):
    lo,hi=root(p)
    print("radius x1e12",lo*10**12//1,-(-hi*10**12//1))
R=F(7,10**9)
assert R**2>=eps*(1+R)
print("noise probability x1e20",-(-eps*10**20//1))
print("fraction upper ppb",-(-R*8*49*s*s/v*10**9//1))
assert (R+2*eps)*392*s*s/v<F(183,10**9)
print("rectangular temperature bound below 183 ppb")
