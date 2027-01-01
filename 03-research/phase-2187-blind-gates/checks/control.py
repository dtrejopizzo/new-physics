from fractions import Fraction as F
from itertools import product
from math import isqrt
one=F(1)
lo,hi=F(47,100),F(53,100)
def check_flags():
    count=0
    for p,L,b1,b2,e,f in product((lo,F(1,2),hi),(F(95,100),one),(0,F(1,100)),(0,F(1,20)),(F(95,100),one),(F(97,100),one)):
        r1,r2=p*(1-b1),p*(1-b2)
        a=L*r1*e
        b=L*r1*f
        c=L*r2*f
        ab=L*r1*e*f
        ac=L*r1*r2*e*f
        assert a*c/ac==L and a*b/ab/L==r1
        assert min(a,b,c,ab,ac)>F(16,100)
        count+=1
    return count
print("gate checks",check_flags())
Q=10**24
root=F(isqrt(97*Q*Q//100),Q)
def loss(c):return lo*(1-c)/(2*hi*c)
def threshold(c):return F(7,10)*(1+2*c*c)/3
assert threshold(root)<=F(686,1000)<threshold(root+F(1,Q))
assert F(6804431,10**9)<loss(root+F(1,Q))<=loss(root)<F(6804432,10**9)
print("critical private miss in billionths",6804431,6804432)
count=0
for i in range(201):
    c=1-F(i,10000)
    e=loss(c)
    r=hi*(1-e)
    g=lo/(1-r)
    assert lo<=r<=hi and 0<=e<F(5,100)
    assert g-(1-g)*c==c
    assert (1-r)*c==(1-hi)-(hi-r)*c
    for L in (F(95,100),one):
        # transverse read event (live and detected), complement by subtraction
        assert -L*hi*(1-e)*c==-L*r*c
        assert 1-hi-hi*c==(1-2*r)*c
        count+=1
print("matched signal and label checks",count)
def norm(x):return x[0]**2+x[1]**2
count=0
for p,b1,b2,t,c1,c2 in product((lo,F(1,2),hi),(0,F(1,20)),(0,F(1,100)),(F(-1,10),0,F(1,10)),(one,F(98,100)),(one,F(99,100))):
    t=F(t)
    x=(1-t*t)/(1+t*t)
    y=2*t/(1+t*t)
    r=max(lo,p*(1-b1),p*(1-b2))
    ratios=[]
    for c in (c1,c2):
        L=(p-(1-p)*x/c,(1-p)*y/c)
        assert L[0]<F(8,100)
        assert 1-norm(L)==2*p*(1-L[0])-(1-p)**2*(1/(c*c)-1)
        ratio2=c*c*max(1,norm((L[0]-r,L[1]))/(1-r)**2)
        assert 1>=ratio2>=(lo/(lo+2*hi*max(b1,b2)))**2
        ratios.append(L)
    if t and c1!=c2:
        X,Y=ratios
        assert (X[0]*Y[1]-X[1]*Y[0])/(Y[1]-X[1])==p
    count+=1
print("complex ratio checks",count)
assert F(81,100)*4*F(75,1000)/(2*F(3,4)**2)==F(216,1000)
def sqrt_down(x):return isqrt(x.numerator*Q**2//x.denominator)
def power_down(x,n):
    y=Q
    while n:
        if n%2:y=y*x//Q
        x=x*x//Q
        n//=2
    return y
def need(h):
    S=(1+3*h)/4
    B=F(7645,10000)
    H=F(85,100)
    A=sqrt_down(S*B)+sqrt_down((H-S)*(H-B))+15*Q//100
    a,b=0,10**13
    assert 100*power_down(A,2*b)<=19*Q
    while b-a>1:
        n=(a+b)//2
        if 100*power_down(A,2*n)>19*Q:a=n
        else:b=n
    assert 100*power_down(A,2*a)>19*Q
    return a+1
for bp in (0,10,30,50,55,60,65,68,70,100):
    beta=F(bp,10000)
    c=lo/(lo+2*hi*beta)
    if c*c<=F(97,100):
        print("private basis points",bp,"impossible")
        continue
    h=threshold(c)
    assert c>=F(981,1000)
    print("private basis points",bp,"necessary pairs",need(h))
