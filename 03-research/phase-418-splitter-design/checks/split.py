from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**20//x.denominator)+1,10**10)
c=F(2,5)
def inv(k,L):
    w=(F(22,7)*k/L)**2
    return 1/(1-w/6+w*w/120-w**3/5040)**2
def columns(x,y,z):
    u=1-x
    v=1-y-z
    return ((1+2*inv(1,5)/x+2*inv(2,5)/y)/c**2,
            ((1+x*x)/u**2+2*(1+y)*inv(1,3)/(u*z))/c**2,
            (1+(z/u)**2+(x*z/u-y)**2)/(v*c)**2)
for x,y,z in [(F(1,6),)*3,(F(1,3),)*3,(F(31,100),F(36,100),F(365,1000))]:
    col=columns(x,y,z)
    print('fractions',x,y,z,'column ceilings',*[-(-w//1) for w in col])
    S=max(col)
    assert S<=231
    eps=24*(F(22,7)**2/32)**9+F(22,7)/9000
    a=F('.8')
    N=100000
    gain=(2*eps+up((c+2*eps)/N))/c/a
    for r in range(6,10):
        def bound(m):
            b=N//m
            t=F(r,m-3*r)
            lam=(3+t+up((3+t)**2-8))/2
            scale=up(lam*m/(m-2*r))
            return (scale*up(S*(c+2*eps)/(a*b)+(2*eps*up(F(S))+up(F(2))*F(22,7*4096))**2)+gain+up(t*F(2,10**8))/a)**2
        loss,m=min((bound(m),m) for m in range(3*r+1,61))
        print('resets',r,'anchors',m,'length',N//m,'upper millionths',-(-loss*10**6//1))
        if x==F(31,100) and r<=8: assert loss<F(1,8)
def lower(k,L):
    w=(F(314159,100000)*k/L)**2
    return 1/(1-w/6+w*w/120-w**3/5040+w**4/362880)**2
A,B,C=lower(1,5),lower(2,5),lower(1,3)
def exclude(limit):
    K=limit*c*c
    for i in range(1000):
        x=F(i,1000)
        u=1-x
        d=K-1-2*A/(x+F(1,1000))
        e=K-(1+x*x)/u**2
        if d<=0 or e<=0: continue
        y=2*B/d
        z=2*C*(1+y)/(u*e)
        if y+z>=1: continue
        if K*(1-y-z)**2>=1+(z/u)**2:
            print('unexcluded',i,y*1000//1,z*1000//1)
            return False
    return True
assert exclude(112) and S<114
print("lower 112 excluded, feasible below 114")
