from fractions import Fraction as F
from itertools import product
from math import factorial
for i,j,k,l in product(range(2),repeat=4):
    # pre-transpose word (i,k),(j,l) versus (k,i),(l,j)
    assert (i^k)==(k^i)
    phase=(i^k)*j-(k^i)*l
    block=(0 if i==k else j-l)
    assert phase==block
    assert (i!=k)+(j!=l)==(i^k)+(j^l)
a,c=F(4,5),F(19,20)
det=(1-a)**2-a*a*(1+a*a-2*a*c)
assert det<0 and c>F(16,17)
n,T,d=25000,50000,128
s=F(98,100)**2
w=F(3,1000)
r=s*a*(1-(d*w)**2/2)/2
z=n*r*r/200
upper=4*s/(n*F(4,5)**2*r*r)+8/sum(z**i/factorial(i) for i in range(50))
upper+=8*T*(F(22,7)/(200000-w))**2
f=1-F(99,100)**2
C=(1-f)*a*a/(d*(1-a*a))+f*a*a/2
lower=1/(1+T*C/4)
print('det',det,'upper ppm',int(upper*10**6)+1,'local lower ppm',int(lower*10**6),'ratio upper ppm',int(upper/lower*10**6)+1)
assert upper<F(201,100000) and lower>F(398,100000)
