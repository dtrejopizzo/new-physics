from fractions import Fraction as F
from itertools import product,combinations
W=list(product(range(2),repeat=2))
def s(g,i):return (-1)**(i[0]*i[1]+sum(a*b for a,b in zip(g,i)))
for g,h in combinations(W,2):
    d=[a^b for a,b in zip(g,h)]
    for i,j in product(W,repeat=2):
        M=F(s(g,i)*s(g,j)+s(h,i)*s(h,j),2)
        if sum(d)==2:
            D=(sum(i)-sum(j))%4
            sim=s(g,i)*s(g,j)*(-1)**(i[0]*i[1]+j[0]*j[1])*[1,0,-1,0][D]
        else:
            a=d.index(1)
            sim=(i[a]==j[a])*s(g,i)*s(g,j)
        assert M==sim
print('six pair channels: 96 multipliers')
k=F(25,199)
def R(x,y,z):return ((x+z)**2/(1+k*y)+(x-z)**2/(1-k*y))/2
def f(t):return R((1+t)/2,(1+t)/2,t)
lo,hi=F(64,100),F(65,100)
assert f(lo)<1<f(hi)
for _ in range(32):
    mid=(lo+hi)/2
    if f(mid)>1:hi=mid
    else:lo=mid
print('threshold t outward millionths',lo*1000000//1,-(-hi*1000000//1))
assert R(F(3,4),F(3,4),F(1,2))<1<R(1,F(1,2),F(1,2))
print('equal distance ratios',f(F(1,2)),R(1,F(1,2),F(1,2)))

assert 2-4*(F(64,100)-k)+2*k*k/(1-k*k)**2<0
n=100000
# sharper slope bound H/P on each branch
rho=F(25,56)
worse=4/(n*F(4,199)*f(F(1,2))*(1+rho*F(26,100)/(1-rho*F(3,4)))+80)
better=F(199,n)/R(1,F(1,2),F(1,2))
assert worse>F(199,n) and better<F(177,100000)
print('finite lower and upper',worse,better)

