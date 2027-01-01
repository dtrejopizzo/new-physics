from fractions import Fraction as F
from math import factorial,comb
def exp_upper(x):
    assert x>=0
    return 1/sum(x**j/factorial(j) for j in range(81))
q=F(17,20)
d=F(1,10)
n=25000
lo=n*q*F(3,5)*d*d/2
hi=n*q*2*F(7,5)*d**3/6
t=30
assert lo>t>hi
# binomial Chernoff at log 2 and log 3 using rational exponential bounds
e1=exp_upper(lo/2)/F(1,2)**t
e2=F(1,3)**t*(1-2*hi/10000)**(-10000)
def ceil(x):
    return -(-x.numerator//x.denominator)
print('order 1,2 error upper ppb',ceil(e1*10**9),ceil(e2*10**9))
for m in range(1,9):
    # derivative of x^(m+1)(1-x)^(m+1) extended by zero
    coeff=[((-1)**i*comb(m+1,i)*factorial(m+1+i)//factorial(1+i),1+i) for i in range(m+2)]
    for j in range(m):
        assert sum(F(c,p+j+1) for c,p in coeff)==0
    assert sum(F(c,p+m+1) for c,p in coeff)!=0
    a=F(1,2*m+3)
    assert 2*m*a-(2*m+2)*a==(2*m+1)*a-1==-2*a
    print('order',m,'risk exponent',2*a)
