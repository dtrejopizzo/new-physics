from fractions import Fraction as F
from math import comb,factorial
def at(x,n):
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n+1))
lo=16*at(F(1,5),15)-4*at(F(1,239),4)
hi=16*at(F(1,5),14)-4*at(F(1,239),5)
def moment(k):
    # convolution of uniform laws of widths 1/4 and 3/4
    return sum(comb(k,j)*F(1,4)**j*F(3,4)**(k-j)/((j+1)*(k-j+1)) for j in range(k+1))
m=[moment(j) for j in range(24)]
def band(n):
    return sum((-1)**k*F(2**(2*k+1),factorial(2*k+1))*sum((-1)**j*comb(2*k,j)*m[j]*m[2*k-j] for j in range(2*k+1)) for k in range(n+1))
# squared norm: 16/9 times (1/2+1/6)
L=F(32,27)-band(10)/lo
U=F(32,27)-band(9)/hi
err=(4/(3*lo))**2/80/(1-2/lo)
def show(a,b):
    print(a*10**6//1,-((-b*10**6)//1))
show(L,U)
show(L-err,U)
show((L-err)*F(9117,10000)**2,U*F(9118,10000)**2)
