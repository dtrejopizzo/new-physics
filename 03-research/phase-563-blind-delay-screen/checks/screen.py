from fractions import Fraction as F
from math import comb
N=2**34
w=F(1,2**23)
g=w/800
band=F(1,4096)
drift=F(4,10**6)
pi=F(22,7)
assert 255*F(1,2**20)+w<band
assert (16-drift)*g-drift*band>F(20,N)
assert (16+drift)*F(6,100)+16*band+F(20,N)<1
tail=2*F(4,20)**16*(1+F(20,15))
clean=comb(32,3)*(pi*16*band)**6
assert clean+tail+F(4,10**7)<F(5,10**7)
p=F(1,2)+1/(4*F(314,100)*16*F(6,100))+F(6,100)
bad=sum(comb(32,j)*(1-p)**j*p**(32-j) for j in range(3))
assert bad<F(15,1000)
reuse=F(2,40)*(1-(pi/40)**2)**32
assert reuse>F(4,100)
assert (1-bad-tail)*F(204,10**6)-F(4,10**7)>F(8,40000)
print('clean intrinsic upper ppb',1+int((clean+tail)*10**9))
print('remote acceptance upper ppm',1+int(bad*10**6))
print('reused coarse pass lower ppm',int(reuse*10**6))
