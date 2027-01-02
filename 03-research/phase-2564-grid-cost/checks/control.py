from fractions import Fraction as F
from math import factorial
p=F(22,7)
R=10**8
D=8*512*p*R
A2=F(3,2)*128*(p/4)*(3*p/2)**2
E2=64*p*(2*p)**33*F(34,33)/factorial(32)
assert D<129*10**10 and E2<F(42,100000)**2
drive=8*33*A2/R
assert drive<F(9,1000)
floor=1-D/(130*10**12)-F(1,100)-2*F(42,100000)-2*drive
assert floor>F(96,100) and F(100,109)<F(92,100)
print('duration upper',int(D)+1,'drive norm upper ppm',int(drive*10**6)+1)
print('mean lower ppm',int(floor*10**6))
