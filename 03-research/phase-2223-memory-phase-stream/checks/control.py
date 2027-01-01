from fractions import Fraction as F
from math import comb
n,h,r=1000,900,630
y,z=F(3,2),F(4,5)
bright,dark=F(3,4),F(1,2)
pi=F(1,10)
stay=F(999,1000)
rise=pi*(1-stay)/(1-pi)
assert pi*stay+(1-pi)*rise==pi
def reward(p):
    return max(1,z*(1+(y-1)*p))
W=pi*reward(bright)+(1-pi)*reward(dark)
upper=W**n/z**h/y**r
tail=sum(comb(h,j)*bright**j*(1-bright)**(h-j) for j in range(r,h+1))
lower=pi*stay**(n-1)*tail
print('rise, W',rise,W)
for label,v in [('iid upper',upper),('persistent lower',lower)]:
    print(label,'floor in 1e-24 units',v*10**24//1)
assert lower>F(3,100) and upper<F(1,10**10)
assert W**n/z**h/y**r < stay**n
