from fractions import Fraction as F
from itertools import product
from math import comb,prod
W=list(product(range(2),repeat=4))
R=range(5)
a=F(2,5)
def P(x,y):
    return prod(a*(s+i) if j else 1-a*(s+i)
                for s,i,j in zip((1,1,0,0),x,y))
rows=[[sum(P(x,y) for x in W if sum(x)==r)/comb(4,r) for y in W] for r in R]
odd=[sum(v for y,v in zip(W,row) if sum(y)%2) for row in rows]
print(odd)
assert min(odd)>F(477,1000) and max(odd)==F(528,1000)
n=100000
err=F(4,100)
p=F(475,1000)
assert min(odd)*(1-(3*err/2)**2)>p
v=F(88,100)
b=F(28,100)**2/8
m=40000
tail=F(n,4)/(n*p-m)**2
ref=b*b+((1+b)**2-(v-b)**2)/m+tail*F(6,100)**2
assert ref<F(103,10000)**2
assert F(528,472*n)<F(34,10000)**2
risk=(F(112,n)+(F(103+34,10000)+err**2)**2)/v**2
assert risk<F(176,100000)<F(177,100000)
assert F(7324,3*n)<F(157,1000)**2
print('calibration MSE bound',ref)
print('disk risk bound',risk)

