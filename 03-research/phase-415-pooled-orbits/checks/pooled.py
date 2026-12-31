from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**20//x.denominator)+1,10**10)
S=231
eps=24*(F(22,7)**2/32)**9+F(22,7)/9000
c=F(2,5)
eta=F('.8')
N=100000
gain=(2*eps+up((c+2*eps)/N))/c
for k,r,L in [(N,0,0),(5000,4,0),(3000,4,0),(3000,2,F(1,15000)),(3500,2,0)]:
    variation=F(r*(k*k-1),3*k*(N-k+1))+L**2*F(k*k-1,6)
    variance=S*(c+2*eps)*(F(1,k)+F(1,N))
    risk=((up(variance*eta+(eta*(up(variation)+2*eps*up(2*S)))**2)+gain)/eta)**2
    if k==3000: assert risk<F(1,8)
    print(k,r,L,'upper millionths',-(-risk*10**6//1))
