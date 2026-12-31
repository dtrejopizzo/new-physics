"""Integer enclosures of the information budget, capital and binomial tails."""
from fractions import Fraction as F
from math import factorial
n=50000
h=F(1707,4000)
k=F(5622,10**6)
A,B,Q,R,g=map(F,('0.018','0.011','0.036','0.083','0.01161'))
def log_upper(x):
    u=(x-1)/(x+1)
    assert abs(u)<1
    return 2*(sum(u**j/j for j in range(1,20,2))+abs(u)**21/(21*(1-u*u)))
def exp_bounds(x):
    assert 0<x<1
    s=sum(x**i/factorial(i) for i in range(13))
    return s,s+x**13/factorial(13)/(1-x/14)
assert h*log_upper(h*8/3)+(1-h)*log_upper((1-h)*8/5)<k
assert (3*(exp_bounds(16*A)[1]+exp_bounds(16*B)[1])+2)/8<exp_bounds(16*g-k)[0]
assert 1+A>1+B>1+B-2*B/R>0 and 1+A-2*A/Q>0
def above(y,m):
    return (1+A)**y*(1+B)**(n-y-m)*(1+B-2*B/R)**m>10**9*(1+g)**n
assert above(21000,309)
print('budget, tilt, positivity and capital passed')
def tail(p,test):
    # Scale the mode to 10^30 and propagate outward with directed integer rounding.
    a,b=p.numerator,p.denominator-p.numerator
    mode=(n+1)*a//(a+b)
    scale=10**30
    lower=scale
    bad=scale*test(mode)
    for step in (-1,1):
        lo=hi=scale
        i=mode
        while 0<=i+step<=n:
            u,v=((n-i)*a,(i+1)*b) if step==1 else (i*b,(n-i+1)*a)
            assert 0<u<=v
            lo=lo*u//v
            hi=(hi*u+v-1)//v
            i+=step
            lower+=lo
            if test(i):
                bad+=hi
    return F(bad,lower)
tails=[tail(h,lambda i:i<21000),tail((1-2*h)*R/2,lambda i:i>309),
       tail(h*Q+(1-h)*R,lambda i:i>3350)]
print('upper millionths',*[1+int(x*10**6) for x in tails])
print('power lower millionths',int((1-sum(tails))*10**6))
w=2*h
assert (w*log_upper(w*4/3)+(1-w)*log_upper((1-w)*4))/6<k
print('one sixth block simulation fits average budget')
