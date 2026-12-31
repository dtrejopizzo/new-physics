from fractions import Fraction as F
from math import comb
def moment(n,j):
    return sum(F(2*(-1)**k*comb(n,k),2*k+j+1) for k in range(n+1))
S=moment(6,0)+9*moment(6,2)
assert S>1
gain=F(3,5)*3*(moment(3,0)**2-F(1,9))/(F(22,7)*S)
eps=F(3,10000)
gap=gain-F(3,4)*F(1,20)-4*eps
n=200
assert gap>F(34,100) and n*gap**2/2>11
N=100000-4*n
k=F(36,100)
r=F(101,100)
tau=F(57,1000)
margin=F(64,1000)/r-2*k*eps-tau
assert margin>0 and N*margin**2/(2*k*k)>14
assert 1+k*k<F(1063,1000)**2 and (F(1063,1000)+k/100)**2/N<F(34,10000)**2
risk=(F(34,10000)+2*eps)/tau+F(1,100)+F(1,2**14)+F(2,2**11)
assert risk<F(82,1000)
print("normalization",S,"ideal contrast lower",gain)
print("robust reference gap",gap,"orientation error below 1/2048")
print("science trials",N,"total absolute risk upper",risk)
