"""Rational staircase comparison, no grid sampling of candidate states."""
from fractions import Fraction as Q
from math import factorial
scale=10**24
def down(x):return Q(x*scale//1,scale)
def certify(a,b):
    # pi^2 > 9.8695. Lower the derivative cost first.
    step=Q(1,10)
    r=Q(0)
    for i in range(600):
        # positive power series gives lower cosh on whole cell
        x=i*step
        c=sum(x**n/factorial(n) for n in range(2,112,2))
        v=down((1-1/(a+b*c))/Q('9.8695'))
        assert abs(v)<1 and abs(r)<1
        if v>=0 and r>=0:return i
        z=v*step**2
        C=sum(z**n/factorial(2*n) for n in range(6))
        S=step*sum(z**n/factorial(2*n+1) for n in range(6))
        # tails < 3e-21 each, denominator > .8
        assert C+S*r>Q(4,5)
        r=down((v*S+C*r)/(C+S*r)-Q(1,10**19))
    raise ArithmeticError("no crossing")
for rho,a,b in [('0.865928','.841','.000185'),('.90','.885','.0000193'),('.94','.933','.000000187'),('.9522','.9472','.000000016'),('.98','.979','.000000000000048')]:
    rho,a,b=map(Q,(rho,a,b))
    i=certify(a,b)
    print(rho,a,b,'cells',i,'energy above',int((rho-a)/(Q('9.87')*b)))
def atan(n):
    return sum(Q((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(14))
pi=16*atan(5)-4*atan(239)
assert Q('9.8695')<(pi-Q(1,10**18))**2<(pi+Q(1,10**18))**2<Q('9.87')
assert 2*Q('.658')**2==Q('.865928')
L=Q('.96461')*(1-Q('.20891'))+Q('.81769')*(Q('.43155')-Q('.6'))
v=2*(Q('.6738')-Q('.66873422'))/Q('.3024')
upper=Q('.81769')**2*Q('.8')**2*2*Q('.059352')*Q('.658')**2
print('gap test',v*(v+L)-upper)
assert v*(v+L)>upper
