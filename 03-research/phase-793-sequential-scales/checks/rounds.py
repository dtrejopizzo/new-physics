from fractions import Fraction as F
from math import factorial

def plan(N,m):
    n=N//(8*m)
    J=max(1,((n-1).bit_length()-1).bit_length())
    return n,J,[n//2**k for k in reversed(range(J))]
for N in [100000]+[2**i for i in range(11,61)]:
    for m in (1,4,16):
        n,J,batches=plan(N,m)
        assert min(batches)>=1 and m*sum(batches)<=N//4
        assert 2**(2**J)>=n
        # log2(a_final sqrt n), with a_initial=1
        x=F(n.bit_length(),2)
        for k in reversed(range(J)):
            x=max(2*k,(x+2*k)/2)
        assert x<=4
n,J,batches=plan(100000,16)
print('batches per round',16,'attempts per batch',*batches)
print('total batches',16*J,'total attempts',16*sum(batches))
for size in batches:
    t=next(F(i,1000) for i in range(1,1001)
           if sum((size*F(i,1000)**2)**a/factorial(a) for a in range(30))>2*16*J*20)
    print('simultaneous empirical root radius',size,t)
# Algebra for interpolation error, test sparse rows and both signs
for a in (F(1,8),F(1),F(3)):
    for i in range(41):
        for j in range(41):
            p,h=F(i,40),F(j,40)
            assert p*p<=2*(h*h+a*a)*(1+abs(p-h)/a)**2
            assert h*h+a*a<=(p+abs(p-h)+a)**2
print('schedule and 5043 scale comparisons OK')
