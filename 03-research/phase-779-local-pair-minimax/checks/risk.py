from fractions import Fraction as F
from math import factorial

def exp_upper(x):
    assert 0<=x<12
    return sum(x**j/factorial(j) for j in range(11))+x**11/factorial(11)/(1-x/12)

def risk(N,eta,k,m):
    assert m%k==0
    q=eta**4/2
    a=N//(2*k)
    b=N//(2*m)
    assert (k-1)*a+m*b<=N
    # average path length, convex chord bounding the exponential
    d=(F(k-1,a)+F(1,b))/q
    mean=(F(k-1,2*a)+F(1,b))/q
    if 6*d>=12: return F(4)
    upper=mean/d*(exp_upper(6*d)-1)+2*mean+F(1,12*m*m)
    return min(4,4*upper)
for eta in (F(4,5),F(1,2),F(1,10)):
    for k in (2,4,10,20):
        r=risk(100000,eta,k,2*k)
        print('eta',eta,'range 1/'+str(k),'bins',2*k,'risk upper millionths',-(-r*10**6//1))
