from fractions import Fraction as Q
d=Q(4,15)
g=2*d
def model(angle,flip):
    p=d*angle**2/2
    h=g-p
    w=(2*p+(1-h)**2)/2
    win=1-(1-g)**2/2
    L=(1-2*flip)*Q(3,4)*d*(1-w)*(1-p)**10
    bright=(g+d)*(1-h)**11+11*g*(1-h)**10
    R=win*Q(3,4)*d+12*p+bright/2
    return L,R
def margins(L,R,u,cut):
    c=5*u*u/9
    null=u*u*Q(113487,10**6)/(9*(u-c*Q(17,9)))
    alt=-u*(2*L-R)/9+c*Q(13,81)*R
    return 70000*(u*cut-null),70000*(-u*cut-alt)
from math import comb,factorial
def tail(x):
    assert x>0
    return 1/sum(x**i/factorial(i) for i in range(50))
rad=Q(1,100)
a=Q(9,100)
assert (Q(8,25)*(a-a**3/6))**2>8*rad**2
phase=4*tail(84000*rad**2/(2*(Q(42,100)+2*rad/3)))
L,R=model(Q(8,100),Q(1,200))
sign=15*tail(600*L**2/2)
e0,e1=margins(L,R,Q(7,100),Q(153,10000))
for label,p in [('phase',phase),('polarity',sign),('false positive',tail(e0)),('false negative',phase+sign+tail(e1))]:
    print(label,'upper ppm',-(-p*10**6//1))
    assert p<Q(1,100)
print('slope floor ppm',L*10**6//1,'second ceiling ppm',-(-R*10**6//1))
print('F floor ppm',L**2*10**6//R)
blind=2*Q(3,4)*d*sum(comb(10,k)*(1-d)**(10-k)*d**k*Q(comb(k,k//2),2**k) for k in range(0,11,2))
print('blind slope upper ppm',-(-blind*10**6//1))
assert blind<Q(1,10)
assert 2*d+Q(0)<1 and 2*d+d<1
