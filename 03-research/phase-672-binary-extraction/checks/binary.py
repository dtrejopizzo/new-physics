from fractions import Fraction as F
from itertools import product
S=8
B=2304
q=17
assert 2*B*S<2**(q-1)
assert 2*S*S*q<=B
for i,j,k,l in product(range(S),repeat=4):
    phase=all((int(a==i)+int(a==j)-int(a==k)-int(a==l))%4==0 for a in range(S))
    value=F(phase,2)+F(i==j==k==l,2)
    assert value==F((i==k and j==l)+(i==l and j==k),2)
pairs=F(B,3)-F(2,9)*(1-F(-1,2)**B)
rate=60+56*pairs/B
assert F('78.66')<rate<F('78.67')
assert (rate-4)/56>F('1.3332')
assert rate*4/5>60
print('pair resolution OK, frame bits',2*S*S*q,'two buffers plus waiting state',4*S*S*q+2)
print('78.66 < steady trace < 78.67, internal Fisher ratio > 1.3332')
N=43*B
live=42*B
p=126
assert N<=100000
ratio=F(N,live)*(F(1,4)+p*p/(rate-4))/(F(1,4)+F(p*p,56))
assert ratio<F('.77')
print('slots',N,'decoded',live,'local risk ratio < .77')
