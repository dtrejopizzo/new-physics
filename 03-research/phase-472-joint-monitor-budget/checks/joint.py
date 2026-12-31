from fractions import Fraction as F
from math import isqrt
b=F(1,10000)
N=100000
def up(x):
    return F(isqrt(x.numerator*10**16//x.denominator)+1,10**8)
for cells in (1,100,200,300,400,500,1000):
    tv=0
    for d in (11,256):
        delta=(8*b/d+b*(up(F(1,d))+b/(1-b))**2+b*b/(2*(1-b)**2))/cells
        tv+=F(4,3)*up(8*N*delta)
    print(cells,-(-tv*10**6//1),int(max(0,1-tv)*500000))
    if cells>=300: assert tv<F(9,10)
