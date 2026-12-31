from fractions import Fraction as F
N=100000
e=F(1,5**16)
r=F(1,10**10)
d=r+e
assert d<F(1,2)
angle=d/(1-d)
penalty=4*10*N*angle
R=F(43055,10**6)+penalty
L=F(98307,10**6)-penalty
assert R<L
print('penalty upper, disk risk upper, oracle lower, reduction lower in millionths')
print(-(-penalty*10**6//1),-(-R*10**6//1),int(L*10**6),int((1-R/L)*10**6))
