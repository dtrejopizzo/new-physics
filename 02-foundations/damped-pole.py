"""Validated two-column Bloch flow. Picoseconds, angular rates, fixed intervals."""
from fractions import Fraction as F
from math import isqrt

B=10**32
def check(c):
    if not c:
        raise ArithmeticError('damped line')
class I:
    def __init__(self,x=0,y=None):
        if isinstance(x,I):
            self.l,self.h=x.l,x.h
        else:
            self.l=int(F(x)*B//1)
            self.h=-int(-F(x if y is None else y)*B//1)
        check(self.l<=self.h)
    @staticmethod
    def raw(a,b):
        r=object.__new__(I)
        r.l,r.h=a,b
        return r
    def __add__(a,b):
        b=I(b)
        return I.raw(a.l+b.l,a.h+b.h)
    __radd__=__add__
    def __neg__(a):
        return I.raw(-a.h,-a.l)
    def __sub__(a,b):
        return a+-I(b)
    def __rsub__(a,b):
        return -a+b
    def __mul__(a,b):
        b=I(b)
        w=[a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h]
        return I.raw(min(w)//B,-(-max(w)//B))
    __rmul__=__mul__
    def __truediv__(a,b):
        b=I(b)
        check(b.l>0)
        return a*I.raw(B*B//b.h,-(-B*B//b.l))
    def sqrt(a):
        return I.raw(isqrt(B*a.l),isqrt(B*a.h)+1)
    def wide(a,b):
        return a+I(-F(b),F(b))
    def positive(a):
        return a.l>0

def show(label,x):
    print(label,x.l*10**10//B,-(-x.h*10**10//B))
def atan_inv(n):
    a=sum(F((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(25))
    return I(a-F(1,51*n**51),a)
omega=(16*atan_inv(5)-4*atan_inv(239))/250
a=(I(27)/(8*omega*omega*62500+27)).sqrt()
rt=I(2).sqrt()

def exp(x):
    check(-10*B<=x.l<=x.h<=10*B)
    # exp(x/16) through degree 32, then square four times.
    y=I(1)
    for n in range(32,0,-1):
        y=1+x*y/(16*n)
    y=y.wide('1e-34')
    for _ in range(4):
        y=y*y
    return y

def flow(T,cut,duration=None,coherence='1000'):
    T=I(T)
    final=I(duration) if duration else T
    rate=I(1)/I(coherence)
    check(rate.h<=B//200 and T.h<=100*B)
    switch=I(cut).wide('1e-11')
    def test(t):
        return 2-exp(-t/10)-exp((T-t)/10)
    check((-test(I.raw(switch.l,switch.l))).positive())
    check(test(I.raw(switch.h,switch.h)).positive())
    if final.h<switch.l:
        pieces=[(I(),final,1)]
    else:
        check(final.l>switch.h)
        pieces=[(I(),switch,1),(switch,T-switch,-1)]
        check(final.l==T.l and final.h==T.h)
    x,z,v,w=I(),I(1),I(1),I()
    for start,length,sign in pieces:
        n=1+length.h*2//(5*B)
        h=length/n
        check(0<h.l<=h.h<=5*B//2)
        for step in range(n):
            left=start+step*h
            offset=-omega*exp(-left/10) if sign==1 else omega*exp((T-left)/10)
            coeff=[offset+sign*omega]
            for k in range(1,28):
                offset=-offset*h/(10*k)
                coeff.append(offset)
            def advance(u,b):
                # u'=f b, b'=-f u-rate b. Taylor variable is step fraction.
                U,V=[u],[b]
                for k in range(28):
                    ub=sum(coeff[j]*V[k-j] for j in range(k+1))
                    bv=sum(coeff[j]*U[k-j] for j in range(k+1))
                    U.append(h*ub/(k+1))
                    V.append(-h*(bv+rate*V[k])/(k+1))
                rem=F(12,4**29)
                return sum(U).wide(rem),sum(V).wide(rem)
            x,v=advance(x,v)
            z,w=advance(z,w)
    check(x.positive() and z.positive() and v.positive() and (-w).positive())
    return x,z,v,w

def crossing(left,right):
    x,z,_,_=left
    X,Z,_,_=right
    check((rt*z-x).positive() and (X-rt*Z).positive())
def gain(z):
    return z*z/(a*a)-1

print('outward endpoints, scale 1e10')
cut='93.068982183393'
l=flow(100,cut,'88.6004600')
r=flow(100,cut,'88.6004601')
crossing(l,r)
star=I.raw(r[1].l,l[1].h)
show('supremal axial component',star)
show('supremal relative gain',gain(star))
show('supremal information',star*star*F(4,5))
l=flow('92.4648473','85.534339948940')
r=flow('92.4648475','85.534340148921')
crossing(l,r)
# Duhamel error for unknown duration in this interval.
z=l[1].wide('0.0000000026')
show('resonant axial component',z)
show('resonant relative gain',gain(z))
show('resonant information',z*z*F(4,5))
show('relative-gain gap',gain(star)-gain(z))
show('label flip',(1-a/z)/2)
show('cut',(z+a)*F(2,5))
m=(z-a)*F(2,5)-I('.0002')
check(m.positive() and (27000*m*m-14).positive())
check((gain(z)-I('.2409964')).positive() and (I('.2409975')-gain(star)).positive())
check((I('0.000001')-gain(star)+gain(z)).positive())
for t,s,sgn in [('80.738336','73.809979573976',-1),('80.738337','73.809980573665',1)]:
    x,y,_,_=flow(t,s)
    check(((x-rt*a)*sgn).positive() and (rt*y-x).positive())
    show('start residual '+t,x-rt*a)
for c,sgn in [('240.43129',-1),('240.43132',1)]:
    x,y,_,_=flow(100,cut,coherence=c)
    check(((x-rt*a)*sgn).positive() and (rt*y-x).positive())
    show('coherence residual '+c,x-rt*a)
print('PASS joint pole and dephasing')
