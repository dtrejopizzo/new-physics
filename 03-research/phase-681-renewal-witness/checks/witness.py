from fractions import Fraction as F
w,v=F(49,50),F(24,25)
assert 7+56==63
def link(n,x,z):
    a=F(16,25)*z
    d=a/F(16,25)
    return 2*(n*(a/2-x)-d)**2/(n*(1+d)**2)
m=24000
null=m*(F(4,25)-F(1,9))**2/2
power=m*(F(1,4)*(1+8*v)/9-F(4,25))**2/6
n,k=26000,7000
assert 1+v*v>F(69,50)**2
low=F(1,2)+w*F(69,50)/4
assert low>F(159,200)
for name,x in [('witness null',null),('link',link(m,F(1,4),w)),('witness miss',power),('herald',link(n,F(k,n),1)),('local null',2*k*(F(159,200)-F(3,4))**2),('Bell miss',2*k*(low-F(159,200))**2)]:
    print(name,x.numerator//x.denominator)
    assert x>25
assert F(27,10)**25>10**10
assert 2*(m+n)==100000
