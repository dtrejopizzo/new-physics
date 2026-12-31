from fractions import Fraction as F
from math import isqrt
N,R=40000,F(3,20)
eps=F(1,10000)
def root(x):
    return F(isqrt(x*10**30//1)+1,10**15)
def check(e,d,b):
    # |p-1/2| <= b for the pointwise comparison. Receiver covers [0,1].
    L=9/(1/(1-R**2)+2*(4*b*b+d*d/4)+42/(N*R**2))
    q=e*F(99,100)
    r=e/(2-e)
    top=(1+2*r)/3
    c=top-r*d*d/6
    assert (1-e)*r-e==-r and c>0
    A=2/(c*q*q)
    U=2*(3+R**2*top**2)/(c*c*q*q)
    bias=200*R*r*d*d/(6*c)
    ideal=U+bias**2
    high=(root(ideal+8*A*A*eps)+400*A*eps)**2
    print(e,d,b,'lower and stressed upper millionths',int(L*10**6),int(high*10**6)+1,
          'ideal and stressed savings ppm',*((1-x/L)*10**6//1 for x in (ideal,high)))
    return high/L
for e in (F(95,100),F(98,100),F(1)):
    for d,b in [(F(0),F(0)),(F(1,5),F(0)),(F(1,5),F(3,100))]:
        ratio=check(e,d,b)
        if e>=F(98,100):assert ratio<F(9,10)
rows=sum(7-j for j in range(4))
phase=1+2*4
controlled=2+2*phase
double=5*controlled+4
pair=rows*5*double+4*phase+6
print('pair stages',rows,'unitaries',pair,'total',pair*N//2,'uniform gate eps',eps/pair)
