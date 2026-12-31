from fractions import Fraction as Q
from math import factorial
sigma=Q(5,10000)
n=5000
d=128*3*2
v=sigma**2/n
radius=Q(18,100000)
tail=Q(12,128)**3/30
assert (radius**2-tail**2)/v>630
assert Q(1,100000)**2/v<=2
assert (200-2-20)**2>40*(d+4)
assert (630-200)**2>40*(d+1260)
assert sum(Q(10**j,factorial(j)) for j in range(24))>20000
assert radius+Q(3,4)*Q(12,1000)**2<Q(3,10000)
N=100000-4*n-800
k=Q(36,100)
eps=Q(3,10000)
t=Q(57,1000)
assert N*(Q(64,1000)-t-2*k*eps)**2/(2*k*k)>14
assert (1+k*k)/N<Q(38,10000)**2
risk=(Q(38,10000)+2*eps)/t+Q(1,2**14)+Q(2,2**11)
assert risk<Q(79,1000)
assert (2*Q(22,7)*18/12)**3*radius<Q(1,5)
assert (260*radius**2/sigma**2)**2/(2*72)<8
assert Q(11,4)**8<4999
print("monitor scalar readings",4*n*d,"science and blanks",N)
print("tail norm bound",tail,"safe science risk upper",risk)
print("false acceptance below 1/20000, false rejection near nominal below 1/5000")
print("fixed schedule necessary trials per command at least 261")
