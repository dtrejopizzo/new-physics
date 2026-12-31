from fractions import Fraction as F
from itertools import product
n=25000
eps=F(1,10**13)
h=F(1,10**34)
a=F(1,10**28)
m=(1,2,1)
weights=[]
for i,j,k,l in product(range(2),repeat=4):
    p,q=i+l,j+k
    weights.append(F(1 if p==q else 2,m[p]*m[q]))
assert min(weights)==F(1,4) and sum(weights)==15
assert 4*n*a< F(1,2*10**7)
assert 4*h*12*64<a
rem=F(1,10**10)
err=F(1,10**20)
x=4*n*(a+h)
assert x+2*x*x<err and 24*x*x/h<rem
for t in [F(11,100),F(90,100),F(95,100),F(98,100)]:
    for K in (8,108):
        gap=F(1,9*K*K)
        passive=n*((15-gap)*t**8+27*eps)/128
        upper=(F(1920)/t**8+eps*32768/t**16)/n
        joint=225/upper
        # ||W S|| <= 2n
        bayes=(joint-4*n*rem)/(1+err)-(passive+4*n*rem+rem**2)/(1-err)
        print(t,K,int(10**9*(joint-passive)//1),int(10**12*(225/passive-upper)//1),int(10**9*bayes//1))
