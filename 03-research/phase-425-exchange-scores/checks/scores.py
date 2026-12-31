from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
pi=F(22,7)
d=F(9,4)
beta=1/d
j=F(1,500)
def radius(L):
    return 1/(1-(pi*L)**2/6)
def certify(R,ticks=12,cells=8):
    # Independent centered jitter before digital gate, within-band energy cell errors.
    p=F(314,100)
    h=F(1,R-1)
    tail=(h+5*h*h/(p*beta))/(beta*p*p)+j*j
    n=15000
    mu=50000*F(8,10)**2*(1-tail)/2
    assert (mu-n)**2/(2*mu)>12 and mu>n
    def rms(f,base,energy=False):
        B=base*radius(f/ticks)
        if energy: B*=radius(F(1,cells))
        bias=(tail*(B+1)+base*2*pi*pi*f*f*j*j)/(1-tail)
        if energy: bias+=2*B/F(1000)
        return up(B*B/n+bias*bias)
    a=rms(1+beta/2,2*pi,True)
    s=rms(F(1),up(F(2)))
    w=rms(2+beta/2,F(2))
    risk=F(1,n)+2*(a*a+(a+s)**2+w*w)+2/F(27,10)**12
    return risk
for r in [20,24,28,32,48,64,96]:
    print(r,-(-certify(r)*10**6//1))
assert certify(24)<F(722,10000)
assert certify(32)<F(469,10000)
assert 2+beta/2+2+beta < 12
assert (2+beta/2)*d==5 and d%1==F(1,4)
def add(*xs): return tuple(map(sum,zip(*xs)))
def mul(x,y):
    a,b=x
    c,d=y
    return a*c-b*d,a*d+b*c
def bar(x): return x[0],-x[1]
def rot(k): return [(1,0),(0,1),(-1,0),(0,-1)][k%4]
def sub(x,y): return add(x,mul((-1,0),y))
def scale(x,n): return mul((F(1,n),0),x)
def coeff(r,h):
    return add(*(mul(rot(j),mul(r[i],bar(r[j]))) for i in range(3)
                 for j in range(3) if i-j==h))
def recover(r):
    # C1 = A + iB, conjugate C-1 times i = A - iB
    a=coeff(r,1)
    b=mul(rot(1),bar(coeff(r,-1)))
    return scale(add(a,b),2),mul(rot(-1),scale(sub(a,b),2)),coeff(r,2)
# Row-product normalization identities on exact Hermitian fixtures.
for x,y,w in [((1,2),(-1,1),(2,0)),((0,0),(0,0),(0,0))]:
    p=[11,12,13]
    rows=[[(11,0),x,w],[bar(x),(12,0),y],[bar(w),bar(y),(13,0)]]
    for k,row in enumerate(rows):
        A,B,_=recover(row)
        s=add(x,y)
        xx=scale(A,p[k]) if k!=2 else sub(s,scale(B,p[k]))
        yy=scale(B,p[k]) if k!=0 else sub(s,scale(A,p[k]))
        assert (xx,yy)==(x,y)
print('normalized three-row identities passed')
