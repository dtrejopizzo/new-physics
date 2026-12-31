from fractions import Fraction as F
from math import factorial
def atan(n):
    return sum(F((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(24))
p=16*atan(5)-4*atan(239)
eps=F(20,5**49)
def series(x,odd):
    return sum((-1)**j*x**(2*j)/factorial(2*j+odd) for j in range(5))
def bracket(n,odd):
    y=(p+eps)/n
    return series(y,odd)-y**10/factorial(10+odd),series((p-eps)/n,odd)
N=100000
target=1-F('3.94')/100000
c,C=bracket(6145,0)
def interval(m,achieve):
    a,A=bracket(m+1,0)
    def g(b):
        return b*b/(1+(N-1)*(1-b*b))
    return (c*c if achieve else 1)*g(a),(C*C if achieve else 1)*g(A)
for design in (False,True):
    l,h=1,10**6
    while l+1<h:
        m=(l+h)//2
        a,A=interval(m,design)
        if A<=target: l=m
        else:
            assert a>target
            h=m
    assert interval(l,design)[1]<=target<interval(h,design)[0]
    print('achievable' if design else 'necessary',h)
b,_=bracket(503,0)
assert (c*b)**2>target
print('independent sufficient levels',N*501+1)
print('variance floor',int(N*target/(4*(1-target))))
