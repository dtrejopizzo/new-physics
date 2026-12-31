from fractions import Fraction as F
from math import isqrt
def g(b):
    a=F(1,25)+F(b)/4
    t=a*a-F(1,10000)
    n=10**12
    m=isqrt(t.numerator*n*n//t.denominator)
    return a-F(m+1,n),a-F(m,n)
base=g(F(1,10))
upper=20*((2*g(0)[1]+g(F(3,10))[1])/3-base[0])
lower=2*(3*g(F(1,6))[0]+g(F(3,10))[0]+6*g(F(1,30))[0]-10*base[1])
gap=(F(7,150)+F(2,25))*F(25,9)-F(1,4)
assert gap==F(11,108)
gap/=8
print('Triple gap',gap,'pair excess upper',upper,'example lower',lower)
for eta in [F(1,3),F(4,5),F(1,500)]:
    d=eta**2*(eta*gap-(1-eta)*upper)
    rev=eta**2*((1-eta)*lower-eta/2)
    print(eta,'gap less capture allowance',d-F(8,10**6),'reverse ideal',rev)
assert upper<F(44,10000) and lower>F(16,10000)
assert gap>F(127,10000)
assert F(1,9)*(gap/3-2*upper/3)>F(14,100000)
assert F(16,125)*(4*gap-upper)>F(59,10000)
assert rev>F(25,10**10)
assert 12*F(10,25**16)<F(1,10**10)**2
print('Sine eighth-power double capture allowance below 4e-10')
# Exact control from LF1239B. Oriented minors on the first three rows
# and wedge of the unnormalized contrast with the last difference.
def edge(i,j):
    c=(2,2,2,-3,-3)
    d=(0,0,0,1,-1)
    return ((1 if (j-i)%3==1 else -1) if max(i,j)<3 and i!=j else 0,c[i]*d[j]-c[j]*d[i])
def dot(x,y):
    return F(x[0]*y[0],6)+F(x[1]*y[1],120)
n=10**12
def rootup(t):
    return F(isqrt(t.numerator*n*n//t.denominator)+1,n)
info=F(0)
for j in range(5):
    for k in range(j+1,5):
        b=edge(j,k)
        for l in range(5):
            a=tuple(x-y for x,y in zip(edge(k,l),edge(j,l)))
            avg=(dot(a,a)+dot(b,b))/2
            info+=(avg-rootup(avg**2-dot(a,b)**2))/10
print('Example triple FI lower',info,'transition lower',lower/(lower+F(1,2)-info))
assert info>F(3158,10000) and lower/(lower+F(1,2)-info)>F(87,10000)
