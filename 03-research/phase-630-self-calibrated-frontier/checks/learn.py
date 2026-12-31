from fractions import Fraction as F
m=F(1,4)
def point(u):
    eta=1-u*u
    X=(1-m)*(1-u)
    Y=(1-m)**2/(1/eta-m*m+m*m*u*(1+u)/(eta*(1-m)))
    return X,Y
for u in [F(0),F(223,1000),F(224,1000),F(3,10),F(31,100)]:
    x,y=point(u)
    print(u,x,y,x+y)
def total(u): return sum(point(u))
assert F(223,1000)**2<F(1,20)<F(224,1000)**2
assert point(F(224,1000))[0]>=F(582,1000)
assert point(F(224,1000))[1]>F(554,1000)
lo,hi=F(0),F(1)
for _ in range(24):
    mid=(lo+hi)/2
    if total(mid)>1: lo=mid
    else: hi=mid
print('threshold scaled by 10^6',int((1-hi*hi)*10**6),int((1-lo*lo)*10**6)+1)
