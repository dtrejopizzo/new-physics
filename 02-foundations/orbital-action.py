"""Outward rational endpoints for orbital analyzer examples. Time in ps."""
from fractions import Fraction as F
from math import isqrt,factorial
def check(t):
    if not t:
        raise ArithmeticError("orbital action")
scale=10**28
class Interval:
    def __init__(self,a,b=None):
        if isinstance(a,Interval):
            self.lo,self.hi=a.lo,a.hi
            return
        a=F(a)
        b=a if b is None else F(b)
        check(a<=b)
        self.lo=F((a*scale).__floor__(),scale)
        self.hi=F((b*scale).__ceil__(),scale)
    def __add__(s,x):
        x=Interval(x)
        return Interval(s.lo+x.lo,s.hi+x.hi)
    __radd__=__add__
    def __neg__(s):
        return Interval(-s.hi,-s.lo)
    def __sub__(s,x):
        return s+-Interval(x)
    def __rsub__(s,x):
        return -s+x
    def __mul__(s,x):
        x=Interval(x)
        z=[a*b for a in (s.lo,s.hi) for b in (x.lo,x.hi)]
        return Interval(min(z),max(z))
    __rmul__=__mul__
    def inv(s):
        check(s.lo>0)
        return Interval(1/s.hi,1/s.lo)
    def __truediv__(s,x):
        return s*Interval(x).inv()
    def __rtruediv__(s,x):
        return s.inv()*x
    def sqrt(s):
        check(s.lo>=0)
        return Interval(F(isqrt(int(s.lo*scale**2)),scale),
                        F(isqrt(int(s.hi*scale**2))+1,scale))
def series(x,mode):
    # Taylor degree 72. For |x|<=7 the remainder is at most
    # 3^7 * 7^73/73! for exp and either circular function.
    check(-7<=x.lo<=x.hi<=7)
    y=Interval(1)
    z=Interval(0)
    for k in range(73):
        z+=y*mode[k%len(mode)]
        y=y*x/(k+1)
    e=F(3**7*7**73,factorial(73))
    return z+Interval(-e,e)
def exp(x):
    return series(x,[1])
def cos(x):
    return series(x,[1,0,-1,0])
def sin(x):
    return series(x,[0,1,0,-1])
def bisect(test,hi):
    a,b=F(0),F(hi)
    check(test(Interval(a)).hi<0<test(Interval(b)).lo)
    for _ in range(40):
        c=(a+b)/2
        v=test(Interval(c))
        if v.lo>0:
            b=c
        elif v.hi<0:
            a=c
        else:
            check(b-a<F("1e-7"))
            break
    return Interval(a,b)
def show(label,x):
    print(label,(x.lo*10**6).__floor__(),(x.hi*10**6).__ceil__())
def atan_inv(n):
    a=sum(F((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(25))
    return Interval(a-F(1,51*n**51),a)
pi=16*atan_inv(5)-4*atan_inv(239)
a=(27/(8*pi*pi+27)).sqrt()
b=Interval(3).sqrt()*a
rt=Interval(2).sqrt()
omega=pi/250
def clock(target):
    # cosh(T/20) = exp(target/(20 Omega))
    return bisect(lambda t:(exp(t/20)+exp(-t/20))/2-exp(target/(20*omega)),130)
def action(t):
    z=(exp(t/20)+exp(-t/20))/2
    return bisect(lambda u:exp(u/(20*omega))-z,1.5)
print("scale 1e6")
show("action 100 ps",action(Interval(100)))
for m,g in [(Interval(1),Interval(1)),(Interval('.98'),Interval('.95')),
            (Interval(1),(1-a*a).sqrt())]:
    y=m*g/(2+g*g).sqrt()
    angle=bisect(lambda u:g/(2+g*g).sqrt()-cos(u),1.55)
    start=bisect(lambda u:sin(u)*m*g-rt*a,1.55)
    show("start ps",clock(start))
    show("optimal ps",clock(angle))
    show("target angle",angle)
    show("minimum Fisher",y*y*F(4,5))
    show("relative gain",y*y/(a*a)-1)
    show("relabel",(1-a/y)/2)
    show("TV",(y-a)*F(2,5))
    show("cut",(y+a)*F(2,5))
    if g.lo>=F('.94'):
        n=17000 if m.lo==1 else 52000
        margin=(y-a)*F(2,5)-F('.0002')
        check(margin.lo>0 and n*margin.lo**2>14)
old=bisect(lambda u:a-(F(1,3)-a*a).sqrt()-cos(u),1.55)
show("old ps",clock(old))
def damp(r):
    w=(1-r*r/4).sqrt()
    s=bisect(lambda s:(1/rt-r/2)*sin(w*s)-w*cos(w*s),1.5)
    return exp(-r*s/2)*sin(w*s)/w
r0,r1=Interval('.441864'),Interval('.441865')
check(damp(r0).lo>(rt*a).hi and damp(r1).hi<(rt*a).lo)
show("critical ps",1/(omega*Interval(r0.lo,r1.hi)))
check((action(Interval(100))-Interval('.05')).lo>1)
show("finite pole lower gain",exp(Interval('-.2'))/(3*a*a)-1)
v=damp(Interval('.001')/omega)
show("instant upper gain",v*v/(2*a*a)-1)
print("PASS orbital action")
