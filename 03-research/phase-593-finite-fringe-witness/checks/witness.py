from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(60))
n=15000
m=70000
q=F(5,10000)
dz=F(33,1000)
df=F(14,1000)
alpha=tail(n*q)+tail(n*dz**2/2)+tail(m*df**2/2)
assert alpha<F(2,1000)
d2=F(30,1000)+dz+F(2,1000)
assert (3+d2)/16<F(438,1000)**2
Q=q+F(4,100000)
a=F(83,10000)
# use split at .05
assert F(1,20)>4*a/(2-F(1,20))
# p<=.05: sqrt(p)<=a+p/(4a)
s=a+Q/(4*a*(2-F(1,20)))
assert 1/(4*a*(2-F(1,20)))**2>20
assert F(1733,1000)*s+Q<F(30,1000)
gap=F(487,1000)-df-F(1,1000)-F(438,1000)-F(30,1000)
assert gap==F(4,1000)
assert 6*F(1,4)**2*gap==F(15,10000)
powerloss=tail(n*F(30,1000)**2/2)+tail(m*F(13,1000)**2/2)
print('false certificate upper ppm',int(alpha*10**6)+1)
print('ideal miss upper ppm',int(powerloss*10**6)+1)
