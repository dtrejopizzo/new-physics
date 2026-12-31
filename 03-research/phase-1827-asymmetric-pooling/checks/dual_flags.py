"""Rational interpolation and finite operational comparison."""
from fractions import Fraction as F
from math import comb
u=F(2,5)
j=u*u
h=u-j
def L(a):
    c=u-j*(2-a)
    r=u-j*(1+a)
    return 2*j+c+(j+(u-2*j)*a)**2/h+(j*(1-a))**2/r+((u-2*j)*(1-a))**2/(1-3*u+2*j)
def T(a):
    return 4*a*(h*h/(h+u-j*(2-a))+j/(1+a))
def den(a):
    return (3-2*a)*(2+a)*(1+a)
def poly(f,n):
    row=[f(F(i,n)) for i in range(n+1)]
    out=[F(0)]*(n+1)
    p=[F(1)]
    for k in range(n+1):
        for i,c in enumerate(p):
            out[i]+=c*row[0]
        row=[b-a for a,b in zip(row,row[1:])]
        p=[(n*x-k*y)/(k+1) for x,y in zip([0]+p,p+[0])]
    return out
def certify(p):
    n=len(p)-1
    b=[sum(p[i]*F(comb(k,i),comb(n,i)) for i in range(k+1)) for k in range(n+1)]
    print('Bernstein',*b)
    assert min(b)>0
p=poly(lambda a:den(a)*(L(a)-T(a)),5)
assert sum(p)==0
certify([sum(p[:k+1]) for k in range(5)])
def total(a):
    return L(a)+T(a)+L(1-a)+T(1-a)
m=F(1,2)
p=poly(lambda a:den(a)*den(1-a)*(total(m)-total(a)),8)
for _ in range(2):
    q=[p[-1]]
    for x in p[-2:0:-1]:
        q.append(x+m*q[-1])
    assert p[0]+m*q[-1]==0
    p=q[::-1]
certify(p)
opt=total(m)/3
fixed=F(8,15)+F(2,9)
flex=F(8,9)
print('L T optimum fixed flexible',L(m),T(m),opt,fixed,flex)
assert opt>fixed and opt<flex
assert 4**2<50000*(opt-fixed-F(1,1000))**2
print('finite lower',opt-F(4,223)-F(1,1000))
assert opt-F(4,223)-F(1,1000)>fixed
# Direct occupation-law audit at equal mixing for site-one longitudinal signal.
from itertools import product
from collections import defaultdict
def law(x,y):
    dist=defaultdict(F)
    for i,k in product((0,1),repeat=2):
        weight=(1+(1-2*i)*x)*(1+(1-2*k)*y)*F(1,4)
        # Each 0 feeds the shared splitter, each 1 feeds its private port.
        probs=(u*(2-i-k),2*u*i,2*u*k)
        for bits in product((0,1),repeat=3):
            w=weight
            for bit,t in zip(bits,probs):
                w*=t if bit else 1-t
            dist[bits]+=w
    assert sum(dist.values())==1
    return dist
null=law(0,0)
for v in (1,F(-2,3)):
    for t in (1,F(-2,3)):
        plus,minus=law(v,t),law(-v,-t)
        slopes={z:(plus[z]-minus[z])/2 for z in null}
        assert all(not slopes[z] for z in null if not null[z])
        if v==t==1:
            print('fixed flag longitudinal',sum(slopes[z]**2/null[z] for z in null if null[z]))
one=law(1,0)
assert sum((one[z]-p)**2/p for z,p in null.items() if p)==L(m)
# Transverse derivative as separate signed exterior products.
# Real forward term only. Off-diagonal couplings have a common 1/sqrt(2).
# Projected pair columns ss, sr, cs, cr have coefficients 0,1,-1,1
# with 1/sqrt(2) on the middle two.
pair_slope=F(1,4)*(2*u)**2
single_slope=u-pair_slope
assert 2*(pair_slope**2/(null[1,0,1]+null[0,1,1])+
          single_slope**2/(null[1,0,0]+null[0,1,0]))==T(m)
print('balanced direct charge enumeration OK')
assert 288**2<83332 and 3*83332<=5*50000
flex_lower=F(83332,50000)*(F(8,15)-F(1,288)-F(1,1000))
assert flex_lower>opt
print('flexible finite lower',flex_lower)
for z in (F(1,5),F(1,2),F(1)):
    m0=u-j*z
    w=1-2*u+j*z
    c=1/z+(1-u)**2/w+((1-u)**2+u**2)/m0
    assert 2/u-2*(1-z)/m0-z*z*c==z*(F(4,25)-F(11,125)*z)/(m0*w)
print('two-partner subtraction OK')
