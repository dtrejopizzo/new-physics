from fractions import Fraction as F
d=F(13,100)
v=F(98,100)
n=2000
B=F(134598,10**9)*50/49
assert B<F(1172,100000)**2
err=d**4/8
var=(1+d*d)/(n*v*v)+1/(2*n*(n-1)*v**4)
risk=(F(1172,100000)+err/10)**2+var/100+F(1,25*10**8)
floor=F(160365,10**9)
assert risk<F(143,10**6) and risk*100<90*floor
print(B,err,var,risk,100*(1-risk/floor)//1)
