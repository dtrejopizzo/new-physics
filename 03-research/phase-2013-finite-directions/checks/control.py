from fractions import Fraction as Q
from math import factorial
def atan(x):
    a=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(12))
    return a,a+x**25/25
a,b=atan(Q(1,5))
c,d=atan(Q(1,239))
lo,hi=16*a-4*d,16*b-4*c
assert 3<lo<hi<4
def series(x,k):
    low=sum((-1)**j*x**(2*j+k)/factorial(2*j+k) for j in range(8))
    return low,low+x**(16+k)/factorial(16+k)
def bounds(n):
    x,y=lo/(2*n),hi/(2*n)
    return x*series(y,0)[0]/series(y,1)[1], y*series(x,0)[1]/series(x,1)[0]
for den,n in ((100,10),(1000,29),(10000,91)):
    target=1-Q(1,den)
    assert bounds(n-1)[1]<target<bounds(n)[0]
    h=n&-n
    k=n//h
    assert k>1 and k%2==1
    # (1+X^h) times the signed polynomial equals (1+X^n) times the initial block.
    p=[(-1)**(j//h) for j in range(n)]
    assert [x+y for x,y in zip(p+[0]*h,[0]*h+p)]==[1]*h+[0]*(n-h)+[1]*h
    print(den,n,'fraction in millionths',bounds(n)[0]*10**6//1,-((-bounds(n)[1]*10**6)//1))
