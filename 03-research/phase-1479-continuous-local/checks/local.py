from fractions import Fraction as F
k=F(25,199)
def slack(s):return (1+s)*(1+k*s)-4*s*s
l,h=F(2,3),F(7,10)
assert slack(l)>0>slack(h)
for _ in range(36):
    m=(l+h)/2
    if slack(m)>0:l=m
    else:h=m
print('endpoint outward millionths',l*10**6//1,-(-h*10**6//1))
assert k+2/h**2-1-2/l>0
assert k/l**4-1/h**2<0
s=F(2,3)
coef=[k+2/s**2-1-2/s, 1/s**4+2*k/s**2-2/s-1/s**2,k/s**4-1/s**2]
assert coef[0]>0 and coef[2]<0
assert sum(a*s**i for i,a in enumerate(coef))==(1+s)*slack(s)/s**3
print('quadratic at two thirds',coef)
assert (1+3*s)/4==F(3,4)
ratio=1+(1-k)**2*F(1,4)/(1-k*k/4)
assert ratio==F(20895,17531)
print('leading constants',199,199/ratio)

C,H=F(199,1250),F(1,25)
assert 2*(H/2)==H
assert 4*(H/2)**2/(C/2)==F(4,199)
assert 2*C/H**2==199
print('off-diagonal slope',H,'central trace',2*H**2/C)

