from fractions import Fraction as Q
from math import isqrt
l,h=Q(1,15),Q(1,12)
N,K=100000,3000
mu=N*l/2
x=(mu-K)**2/(2*mu)
term=total=Q(1)
for j in range(1,61):
    term*=x/j
    total+=term
upper=(Q(1,K)+Q(9,K*K))/2+1/total
assert upper<Q(13,1000)**2
a,d=Q(19,200),Q(2,5)
b=l/(1-a/2)
assert b*a<=(h-l)*d
js=4*b*(Q(1,4)+11*a*a/8)/(1-5*a*a/4)+8*b*b*a*a/(Q(5,6)-4*b)
jc=b/(1-a*a/4)
lower=1/(N*max(js,jc)+2*Q(22,7)**2/a**2)
assert lower>Q(1,100)**2
for j in range(-1000,1001):
    t=Q(j,1000)
    v,w=(1+t)*(2+t),(1-t)*(2-t)
    A,C=(v+w)/4,(v-w)/4
    assert A==1+t*t/2 and C==3*t/2
    assert A*(1+t*t)-2*t*C==(1-t*t)*(1-t*t/2)
    assert 2*(A*A+C*C)<=9
def micro(v):
    return isqrt(v.numerator*10**12//v.denominator)
print('2001 variance identities; RMS millionths at d=2/5:',micro(lower),micro(upper)+1)
for D in (Q(1,100),1,10,100,1000):
    penalty=128*Q(22,7)**2/D**2
    c=min(Q(1,2),4*l/(4*l+penalty))
    info=4*l*(1-c)**2+penalty*c*c
    assert l<info<4*l
print('5 critical-scale strict bounds passed')
