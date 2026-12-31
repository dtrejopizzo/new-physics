from fractions import Fraction as Q
from math import isqrt
def exp_upper(x):
    term=total=Q(1)
    for i in range(1,61):
        term*=x/i
        total+=term
    return 1/total
def micro(x):
    return isqrt(10**12*x.numerator//x.denominator)
l,h=Q(1,15),Q(1,12)
n,k,N,L=45000,55000,100000,12600
d,a=Q(2,25),Q(1,10)
prior=2*Q(22,7)**2/a**2
A=(4*h/n+6*h/k)/(16*l*l*(1-d)**2)+exp_upper(k*l*d*d)/2
assert A<Q(17,1000)**2
b=l/(1-a/2)
assert b*(1+a/2)<=h
js=4*b*(Q(1,4)+11*a*a/8)/(1-5*a*a/4)+8*b*b*a*a/(Q(5,6)-4*b)
jc=b/(1-a*a/4)
for i in range(-100,101):
    x=Q(i,1000)
    raw=sum((Q(s,2)-x)**2/(1+s*x/2-x*x/2) for s in (-1,1))
    assert raw==2*(Q(1,4)+11*x*x/8-x**4/2)/(1-5*x*x/4+x**4/4)
B=1/(N*max(js,jc)+prior)
assert B>Q(1,100)**2
b=l*(1+a)
assert b/(1-a)<=h
J=4*b/(1-a)**3+2*(4*b*a/(1-a*a)**2)**2/(Q(5,6)-4*b/(1-a*a))
C=Q(1,2*L)+exp_upper((2*l*N-L)**2/(4*l*N))/2
D=1/(4*l*N/(1-2*a*a)+prior)
assert C<Q(631,100000)**2 and D<C
print('fixed RMS lower and upper in millionths',micro(B),micro(A)+1)
print('reversal RMS lower and upper in millionths',micro(D),micro(C)+1)
for t in (Q(2,100),Q(17,1000),Q(1,100)):
    bound=(1/t**2-prior)/J
    print('necessary references for',t, -(-bound.numerator//bound.denominator))
for K in (25000,30000,35000):
    delta=Q(12,100)
    u=(4*h/(N-K)+6*h/K)/(16*l*l*(1-delta)**2)+exp_upper(K*l*delta**2)/2
    print(K,'references RMS upper millionths',micro(u)+1)
