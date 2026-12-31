from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**20//x.denominator)+1,10**10)
S=231
eps=24*(F(22,7)**2/32)**9+F(22,7)/9000
c=F(2,5)
a=F('.8')
N=100000
gain=(2*eps+up((c+2*eps)/N))/c/a
for r in (1,2,3,4,5,6,7,8):
    def bound(m):
        b=N//m
        scale=up(F(2*m,m-2*r))
        return (scale*(up(S*(c+2*eps)/(a*b)+(2*eps*up(F(S))+up(F(2))*F(22,7*4096)+F(3,131072)/a)**2))+gain+F(3,131072)/a)**2
    loss,m=min((bound(m),m) for m in range(2*r+1,61))
    print('resets',r,'anchors',m,'length',N//m,'upper millionths',-(-loss*10**6//1))
    if r<=6: assert loss<F(1,8)
