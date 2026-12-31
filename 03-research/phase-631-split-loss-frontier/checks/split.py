from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**i/factorial(i) for i in range(60))
m=F(1,10)
a,b=F(19,20),F(9,10)
u,v=a*m,b*m
r=F(1,4)
t=u+(1-u)*r
K=a*b*(1-m)**2/((1-u)*(1-v))
X=F(19,20)*(1-t)*F(4,5)
Y=F(19,20)*K*r/t
assert X>F(51,100) and Y>F(62,100)
n=95000
fail=2*tail(9)
for prob,k in [(u,8000),((1-u)*r,18000)]:
    fail+=tail(2*(n*prob-k)**2/n)+2*tail(F(2*k,2500))
assert fail<F(1,200)
gap=F(359,400)*2*m-F(361,400)*(m-u*2*m)/(1-u)
assert gap>F(9,100)
print('X',X,'Y',Y,'gap floor',gap,'failure < 1/200')
