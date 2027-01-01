from fractions import Fraction as F
from itertools import product
from math import factorial
bits=list(product((0,1),repeat=4))
def latent(x,q,branch):
    a,b,c,d=x
    double=int(a*b or c*d)
    corr=(a-b)*(c-d)
    z={1:1,0:0,-1:-2}[corr]
    if branch=='c':
        return z-8*double-q/2
    if branch=='L':
        return q*(z-5*double)-q*q/2*int(not any(x))
    return -18*a*b*c*d
def factors(y,w):
    return (1-y,y-w)
def corrected(y,w,func):
    total=0
    for x in bits:
        coeff=1
        for i in range(4):
            coeff*=factors(y[i],w[i])[x[i]]
        total+=coeff*func(x)
    return total
for x,a,b in product((0,1),repeat=3):
    for i in (0,1):
        pair=(a,b)
        assert sum(factors(x|pair[r],pair[1-r])[i] for r in (0,1))==(2-a-b)*int(i==x)
for q in (F(0),F(1)):
    for mode in ('c','L','I'):
        values=[corrected(y,w,lambda x:latent(x,q,mode)) for y in bits for w in bits]
        print("extrema",q,mode,min(values),max(values))
def finite(eta,p,known,stake):
    q=eta**2
    ans=0
    for branch in (['c'] if known else ['L','I']):
        vals={(y,w):corrected(y,w,lambda x:latent(x,q,branch)) for y in bits for w in bits}
        assert min(1+stake*v for v in vals.values())>0
        # A linked Bell outcome can be taken to be ++ by simultaneous relabeling.
        # The independent audit is invariant under arbitrary port sign relabeling.
        for y,w in product(bits,bits):
            prob=F(1) if known else F(1,2)
            for i in range(4):
                py=p+(1-p)*eta if i in (0,2) else p
                prob*=(py if y[i] else 1-py)*(p if w[i] else 1-p)
            ans+=prob/(1+stake*vals[y,w])
    assert ans < 1-F(1,2500)
    print('inverse margin ppm',int(10**6*(1-ans)))
for known in (True,False):
    finite(F(3,20) if known else F(2,5),F(1,1000),known,F(1,16) if known else F(1,20))

assert sum(F(20)**j/factorial(j) for j in range(40))>2000**2
vac=(0,0,0,0)
hit=(1,0,1,0)
f=lambda x:latent(x,F(1,4),'c')
assert corrected(hit,vac,f)==F(7,8) and corrected(vac,hit,f)==1
