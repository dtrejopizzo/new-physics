from math import factorial
from fractions import Fraction as F
S=10**30
def lower(n,p):
    a,b=p.numerator,p.denominator-p.numerator
    m=(n+1)*a//(a+b)
    mass={m:S}
    total=S
    for d in (-1,1):
        i=m
        lo=hi=S
        while 0<=i+d<=n:
            u,v=((n-i)*a,(i+1)*b) if d==1 else (i*b,(n-i+1)*a)
            assert u<=v
            lo=lo*u//v
            hi=(hi*u+v-1)//v
            total+=hi
            i+=d
            mass[i]=lo
            if hi<1000:
                total+=hi*n
                break
    return {i:x*S//total for i,x in mass.items()}
x0,x1=F(1,256),F(9,1024)
def overlap(n):
    a,b=[lower(n,F(1,2)+9*x/4) for x in (x0,x1)]
    return sum(min(x,b.get(i,0)) for i,x in a.items())
weights=lower(100000,F(4,9))
bound=0
for k in range(43700,45201,25):
    bound+=sum(weights.get(i,0) for i in range(k-24,k+1))*overlap(k)
print('equal prior error lower in parts per million',bound*10**6//(2*S*S))
assert bound*100>2*S*S
N=70000
eta,p=F(4,5),F(1,10)
threshold=F(17,20)
mid=((x1-x0)/2)**2
variance=1/(9*(1-p)*eta)+2*x1*x1/(p*eta)
v=2/(p*eta)
def exponent(t):
    return N*t*t/(2*(v+26*t/3))
assert exponent(F(1,20))>3
assert exponent(F(3,40))>7
assert sum(F(3)**j/factorial(j) for j in range(12))>20
risk=variance/(N*threshold**2)+mid/20
print('risk / midpoint upper ppm',risk*10**6//mid+1)
assert risk<3*mid/5
