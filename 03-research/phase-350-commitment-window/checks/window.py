from fractions import Fraction as F
from math import factorial
from functools import lru_cache
from itertools import product
P,S,a,b,k=map(F,['.09','.16','.04','1/3','.005622'])
d=P/S
@lru_cache(None)
def expm(x):
    assert 0<=x<=100
    # Exact alternating polynomial, then directed rounding to a grid.
    m=360
    assert 100**(m+1)*10**20<factorial(m+1)
    v=F(1)
    for i in range(m,0,-1):
        v=1-x*v/i
    return F((v*10**18)//1,10**18)
def integral(L,c,p,A,B):
    y=c*c*L+c*p*L**2+p*p*L**3/3
    terms=[(a,A),(b,B)]
    for t,v in terms:
        e=expm(L/t)
        y+=2*v*(c*t*(1-e)+p*t*(t-(t+L)*e))
    for (t,v),(s,w) in product(terms,repeat=2):
        r=t*s/(t+s)
        y+=v*w*r*(1-expm(L/r))
    return y
def energy(T):
    A=S*a*a/(a-b)
    B=-S*b*b/(a-b)
    return integral(d,-S*(a+b),S,A,B)+integral(T-d,P,0,A*(expm(d/a)-1),B*(expm(d/b)-1))
D=F('2.26')
assert expm(3*D)>F(1,900)+F(2,10**18)
assert P*900*S/18+2*D*P**2<1
err=F(1,10**14)
assert energy(F('2.2376'))+err<2*k<energy(F('2.2377'))-err
def bounds(T):
    e=energy(T)
    l,h=e-err,e+err
    m4=lambda x:3*x**2+6*x**3+x**4
    m6=lambda x:15*x**3+45*x**4+15*x**5+x**6
    return l/2-h*h/2+m4(l)/12-m6(h)/45,h/2-l*l/2+m4(h)/12
assert bounds(F('2.2454'))[1]<k<bounds(F('2.2456'))[0]
print('Gaussian radius crossing (2.2376,2.2377)')
print('information crossing (2.2454,2.2456)')
print('at lower endpoint upper trillionths',1+int(bounds(F('2.2454'))[1]*10**12))
print('at upper endpoint lower trillionths',int(bounds(F('2.2456'))[0]*10**12))
