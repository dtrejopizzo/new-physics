from fractions import Fraction as F
from math import comb

n,h,r=844,436,315
e,z,y=F(1,100),F(1,2),F(21,5)
b=z*(y-1)
D=1-z-b/4
assert D>0 and z*y>1
a=e+3*e*b*b/(16*D*D)
assert 4*e/3<a<1
B=(a+2*e+2*3*e*b/(4*D))/4
W=1+(z-1)*a+b*B
probs=(1-a,z*(a-B),z*y*B)
counts=(n-h,h-r,r)
assert tuple(v/W for v in probs)==tuple(F(i,n) for i in counts)
upper=W**n/z**h/y**r
lower=comb(n,h)*comb(h,r)*(1-a)**(n-h)*(a-B)**(h-r)*B**r
assert upper/(n+1)**2<=lower<=upper<F(1,10**9)
def tail(N,k,p):
    return sum(comb(N,i)*p**i*(1-p)**(N-i) for i in range(k,N+1))
miss=1-tail(n,h,F(9,10)**4)*tail(h,r,F(99,100)**4)
assert miss<F(1,500)
print('a B W',a,B,W)
for name,v in [('lower',lower),('upper',upper),('honest miss',miss)]:
    print(name,'floor in units of 1e-60',v*10**60//1)
