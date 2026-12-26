"""Exact interval propagation for the selected PA1 models and the OC8 family."""
from fractions import Fraction as Q
from math import isqrt, exp, log, ceil

TABLE = [536870912,[[36864,16737384,55350879,26802384,10065000,13294080,250560,-3962880,12692160],[39809024,68328344,104425889,58263344,-10065000,10298880,17444160,-19630080,5002560],[21327872,41244632,53828417,46170032,4925400,3294720,22758720,20551680,10317120],[56266752,54044712,29664447,49119312,-4925400,-26887680,22461120,3041280,34902720],[73232384,110645144,140724929,133066544,22421400,-29882880,-23259840,-12625920,-35701440],[155357184,135639144,93762879,113217744,-22421400,6289920,-57349440,36218880,-44907840],[89952256,78130216,59061151,102926416,24796200,13294080,250560,-3962880,12692160],[100888576,32101336,52321,7305136,-24796200,10298880,17444160,-19630080,5002560]]]


class I:
    def __init__(self, l, h=None):
        self.l, self.h = Q(l), Q(l if h is None else h)
        if self.h < self.l:
            raise ArithmeticError("bounds")

    def __add__(x,y):
        y = iv(y)
        return I(x.l+y.l,x.h+y.h)

    __radd__ = __add__

    def __neg__(x):
        return I(-x.h,-x.l)

    def __sub__(x,y):
        return x+(-y)

    def __mul__(x,y):
        y = iv(y)
        p = x.l*y.l,x.l*y.h,x.h*y.l,x.h*y.h
        return I(min(p),max(p))

    __rmul__ = __mul__

    def __truediv__(x,y):
        y = iv(y)
        if y.l<=0:
            raise ArithmeticError("mass")
        return x*I(1/y.h,1/y.l)

    def sq(x):
        return I(0 if x.l<=0<=x.h else min(x.l*x.l,x.h*x.h),max(x.l*x.l,x.h*x.h))

    def magnitude(x):
        if x.h<0:
            raise ArithmeticError("no real root")
        g = 10**18
        return I(Q(isqrt(int(g*g*max(x.l,0))),g),Q(1+isqrt(int(g*g*x.h)),g))

    def sign(x):
        return 1 if x.l>0 else (-1 if x.h<0 else 0)


def iv(x):
    return x if isinstance(x,I) else I(x)


def minors(a,b,c,d,e,f):
    return a, a*d-b*b, a*d*f+2*b*c*e-a*e*e-d*c*c-f*b*b


def certify(s,eps):
    def law(x):
        return I(max(0,x-eps),min(1,x+eps))
    scale,rows = TABLE
    ca,cc,w,x,z,y = [],[],[],[],[],[]
    for row in rows:
        a,p,c,_,dx,dy,dz,ey,ez = [Q(j,scale) for j in row]
        ca.append(law(a))
        cc.append(law(c))
        m = law(p)
        u = 2*(law(p+dx/2)-m)
        v = law(p+(dz if s==1 else ez))-m
        w.append(m)
        x.append(u)
        z.append(v)
        y.append((m.sq()-u.sq()-v.sq()-ca[-1]*cc[-1]).magnitude())
    if any(m.l<=0 for m in w):
        return 'mass'
    signs = {0:1}
    for _ in range(8):
        for j in list(signs):
            for bit in (1,2,4):
                k = j^bit
                twice = 2*(w[j]*w[k]-x[j]*x[k]-z[j]*z[k])-ca[j]*cc[k]-ca[k]*cc[j]
                if twice.sign():
                    orient = signs[j]*twice.sign()
                    if k in signs and signs[k]!=orient:
                        raise ArithmeticError("edge parity")
                    signs[k] = orient
    if len(signs)!=8:
        return 'edges'
    gradients = [(x[i],signs[i]*y[i],z[i]) for i in range(8)]
    entries = [sum((d[a].sq() if a==b else d[a]*d[b])/mass
                   for d,mass in zip(gradients,w))-Q(3,50)*(a==b)
               for a,b in ((0,0),(0,1),(0,2),(1,1),(1,2),(2,2))]
    leading = [v.sign() for v in minors(*entries)]
    if leading != [1,1,s]:
        return 'minors'
    return 'certified'


def rare(t):
    # The s=1 law compared with s=0 on real probes. Vary only the missing y axis.
    mass = [3*t/8,Q(1,8)+5*t/8,Q(1,4)+5*t/8,Q(5,8)-13*t/8]
    p = (t/4,-t/4,t/8)
    a,b = (0,0,Q(1,8)),(Q(1,4),0,0)
    rows = [p, tuple(x-y for x,y in zip(a,p)), tuple(x-y for x,y in zip(b,p)),
            tuple(x-y-z for x,y,z in zip(p,a,b))]
    if min(mass)<=0 or sum(mass)!=1:
        raise ArithmeticError("rare mass")
    f = [sum(d[i]*d[j]/w for w,d in zip(mass,rows))
         for i,j in ((0,0),(0,1),(0,2),(1,1),(1,2),(2,2))]
    if min(minors(*(x-(i in (0,3,5))*t/1536 for i,x in enumerate(f))))<=0:
        raise ArithmeticError("rare lower")
    print("t",t,"L1",4*t*t,"lower",t/1536,"y upper %.11g" % float(f[3]))


for power in (3,6,12,24):
    rare(Q(1,2**power))
for units in (1000,300,100,30,10,3,1):
    eps = Q(units,10**6)
    print('radius',eps,'plus',certify(1,eps),'minus',certify(-1,eps))
print('finite test tail %.9f' % (4*exp(-2*10000*.015**2)))

# Sufficient repetitions at fixed statistical tolerances, not optimized counts.
n = ceil(log(80/.05)/(2*(4.e-6)**2))
if not (n<231_000_000_000 and 80*exp(-2*n*(4.e-6)**2)<=.05):
    raise ArithmeticError('box design')
print('forty cells sufficient shots per preparation',n)
tail = 36*exp(-2*2_000_000*.0013**2)
floor = Q(4,3)*(Q(1,25)-14*Q(2,1000))
if not (tail<.042 and floor==Q(2,125)):
    raise ArithmeticError('marginals')
print('marginal design tail %.9f conservative floor' % tail,floor)
print('PASS')
