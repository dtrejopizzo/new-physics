from fractions import Fraction as F
from math import comb, factorial
def up(x):
    return sum(x**j/F(factorial(j)) for j in range(14))+3*abs(x)**14/factorial(14)
x,y,z=F(929,10000),-F(1083,10000),-F(1084,10000)
a=F(1,20)
assert up(x)<=1+2*a-F(255,100000)
assert up(y)<=1-2*a-F(255,100000)
assert 2*(up(a)-1-a)<=F(255,100000)
assert up(z)+2*(up(a)-1)<=1
assert sum(F(41,10)**i/factorial(i) for i in range(30))>60
e=F(1,500)
grid=4096
floor=F(947,1000)
assert 1-2*F(5,31)**2-F(2,4*grid)>floor
G=F(21,5)
lo=2*G*(F(62,1000)-e)
hi=2*G*(F(159,1000)+e)/floor
fac=max([F(1,2)]+[max(abs(1-r),F(1,3))+r/24 for r in (lo,hi)])
risk=(fac*F(5,31)+hi*9/(8*grid))**2+2*G**2*(F(33,100)+e)/4000
assert risk<F(1,100)
print('gain',lo,hi,'conditional bound',risk)
# Condition on active standard count j. The field count given j
# is binomial(6250-j,8/11). Group n into disjoint 20-count bins.
N=6250
den=12**N
num=0
for j in range(420,601):
    # b=0.113, average sine gain in [0.107,0.113].
    assert F(113,1000)*floor>=F(107,1000)
    tables=[]
    for pos in (357,363):
        cumul=[0]
        for k in range(j+1):
            cumul.append(cumul[-1]+comb(j,k)*pos**k*(500-pos)**(j-k))
        assert cumul[-1]==500**j
        tables.append(cumul)
    t=N-j
    w=comb(t,4000)*8**4000*3**(t-4000)
    total=0
    for n in range(4000,4360,20):
        # scores multiplied by 100000
        low=(410000+310*(n+19)+10830*j+20119)//20120
        high=(9290*j+795*n-410000)//20120
        mass=0
        for l in range(n,n+20):
            mass+=w
            w,rem=divmod(w*(t-l)*8,(l+1)*3)
            assert rem==0
        if low<=high and 1650*n-10840*j>=410000:
            assert 0<=low<=high<=j
            total+=mass*min(c[high+1]-c[low] for c in tables)
    num+=comb(N,j)*total*500**(600-j)
print('pass floor per thousand',1000*num//(den*500**600))
