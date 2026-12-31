from fractions import Fraction as F
from math import comb
k=2
alpha=F(98,100)
assert alpha**2<1-F(1,32)
# Original k=2: tanh(1/8)>=1/8-(1/8)^3/3
assert (F(1,8)-F(1,8)**3/3)**2>2*F(8,100)**2
K=15000
n=70000
g=F(89,100)
W=F(11,10)/g/alpha
epsilon=F(8,10)/g/F(122)
assert 122**2<K
risk=sum(comb(k,j)*3**j*((3*W**2)**j/n+((1+epsilon)**j-1)**2) for j in range(1,k+1))/2**k
print('HS squared risk ceiling in millionths',int(risk*10**6)+1)
assert risk<F(2,1000)
# cutoff 1/16; log 15 < 11/4
from math import factorial
assert sum(F(11,4)**i/factorial(i) for i in range(10))>15
assert F(235,100)**2>F(11,2)
assert F(142,10)**2>20*F(22,7)**2
assert F(96,100)**2<F(15,16)
A=F(235,100)+F(4,3)*F(142,10)/64/F(96,100)
assert A*A<F(3,4)*F(314,100)**2
W=F(11,10)/g*2
risk=sum(comb(k,j)*3**j*((3*W**2)**j/n+((1+epsilon)**j-1)**2) for j in range(1,k+1))/2**k
print('original HS squared risk ceiling in millionths',int(risk*10**6)+1)
