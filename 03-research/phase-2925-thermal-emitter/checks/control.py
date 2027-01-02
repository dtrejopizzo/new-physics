from fractions import Fraction as F
from math import comb,factorial
m=16
pi=F(22,7)
r=F(4,5)
C2=F(4**m,comb(2*m,m))
assert C2<9
D=[]
for n in range(m+1):
 D.append((3*(pi*m)**n+r*sum(comb(n,j)*C2*(2*pi*m)**(j-1)*D[n-j] for j in range(1,n+1)))/(1-r))
assert 6*(2*pi*512+pi*m+18)<20000
tail=(1-r)*(D[m]/(2*3*448)**m)**2
heat=1/sum(F(64)**j/factorial(j) for j in range(130))
print('tail, thermal upper in 1e-24',int(tail*10**24)+1,int(heat*10**24)+1)
epsilon=F(1,10**8)
assert 400000*(tail+heat)<epsilon**2
cost=4*F('.12')**2*epsilon
lo=F('.000201123571')-cost
hi=F('.000200524479')+cost
assert lo>hi
print('TV below',epsilon,'risk lower and upper',lo,hi)
