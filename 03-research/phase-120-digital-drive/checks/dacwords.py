"""Outward fixed-point intervals. Times and angular rates in aperture units."""
from math import factorial,isqrt
from functools import lru_cache
from fractions import Fraction as F
S=10**20
class I:
    __slots__=('l','h')
    def __init__(self,l,h):
        assert l<=h
        self.l,self.h=l,h
    def __neg__(x):return I(-x.h,-x.l)
    def __add__(x,y):return I(x.l+y.l,x.h+y.h)
    def __sub__(x,y):return x+-y
    def __mul__(x,y):
        z=x.l*y.l,x.l*y.h,x.h*y.l,x.h*y.h
        return I(min(z)//S,-(-max(z)//S))
    def __truediv__(x,y):
        assert y.l>0
        return x*I(S*S//y.h,-(-S*S//y.l))
    def root(x):
        assert x.l>=0
        return I(isqrt(x.l*S),isqrt(x.h*S)+1)
    def pos(x):return I(max(0,x.l),max(0,x.h))
def Q(n,d=1):return I(n*S//d,-(-n*S//d))
def atan(n,k):return sum(F((-1)**i,(2*i+1)*n**(2*i+1)) for i in range(k))
pi=I(314159265358979323846,314159265358979323847)
assert F(pi.l,S)<16*atan(5,18)-4*atan(239,5)
assert F(pi.h,S)>16*atan(5,19)-4*atan(239,4)
one,two=Q(1),Q(2)
g,lam=Q(1,400),Q(99,100)
tiny=I(-1,1)
assert 4**41*S<factorial(41)
def series(x):
    # exp(x) or trig via the respective real Taylor coefficients
    term=one
    si,co,ex=tiny,one+tiny,one+tiny
    for j in range(1,41):
        term=term*x/Q(j)
        ex=ex+term
        val=term if j%4<2 else -term
        if j%2:si=si+val
        else:co=co+val
    return si,co,ex
def mul(z,w):
    a,b=z
    c,d=w
    return a*c-b*d,a*d+b*c
@lru_cache(None)
def row(i,n,point):
    x=Q(2*i+1,2*n)
    rad=Q(0 if point else 1,2*n)
    s,c,_=series(pi*x)
    E=series(-g*(one-x))[2]
    z=mul((c,s),(c,s))
    z2=mul(z,z)
    z4=mul(z2,z2)
    z8=mul(z4,z4)
    def integ(k,p):
        w=two*pi*Q(k)
        den=g*g+w*w
        a,b=mul((E-p[0],-p[1]),(-g,-w))
        return a/den,b/den
    q=E-lam*((one-E)/g-integ(1,z)[0])
    p7=integ(7,mul(z8,(z[0],-z[1])))
    p8=integ(8,z8)
    p9=integ(9,mul(z8,z))
    re,im=mul(tuple(lam*((p7[j]+p9[j])/two-p8[j]) for j in (0,1)),(z8[0],-z8[1]))
    # perturb ambient Gram, then rotate the midpoint traceless part
    h=I(-rad.h,rad.h)
    sn=s+pi*h
    cn=c+pi*h
    omega=Q(8)*pi
    radius=g+Q(4)*sn*sn+two*omega*(re*re+im*im).pos().root()
    err=radius*h
    A,B,D=q+re+err,im+err,q-re+err
    det=A*D-B*B
    if det.l<=0 or D.l<=0:return None
    factor=(D/det).root()
    r=two*lam.root()*sn
    a=factor*r
    ap=factor*(two*lam.root()*pi*cn-r*omega*B/D-r*(g+a*a)/two)
    w=omega*det.root()/D
    ratio=B/D
    lp= -omega*omega*((D-A)/D+two*ratio*ratio)-a*ap
    l= -omega*ratio-(g+a*a)/two
    app=factor*(-pi*pi*r+two*l*two*lam.root()*pi*cn+(l*l+lp)*r)
    wp=w*(a*a/two+two*omega*ratio)
    z=a*a/two+two*omega*ratio
    wpp=w*(z*z+a*ap+two*omega*omega*((D-A)/D+two*ratio*ratio))
    return a,app+ap*rate,w,wp,wpp
def ceil(x):return (max(-x.l,x.h)+S-1)//S
def rnd(x,d):return ((x.l+x.h)*d+S)//(2*S)
n=160
M=32
N=n*M
rate=I(Q(2176,1000).l,Q(2178,1000).h)
def logsum(k):return n*sum(F((-1)**(j+1),j*73**j) for j in range(1,k+1))
assert F(rate.l,S)<logsum(4)<logsum(5)<F(rate.h,S)
rows=[row(i,N,False) for i in range(N)]
a,r,w,p,z=map(list,zip(*rows))
assert max(map(ceil,a))<=6
assert sum(ceil(v)**2 for v in r)<=N*235**2
assert sum(ceil(v)**2 for v in p)<=N*21**2
assert sum(F(5**j,factorial(j)) for j in range(11))>F(1,1)/F(75,10000)
assert sum(F(16**j,factorial(j)) for j in range(20))>10**6
D=2048
H=1024
q=[0]
for j in range(1,n):
    x=row(2*j-1,2*n,True)[0]
    y=rnd(x,D)
    assert ceil((x-Q(y,D))*Q(2*D))<=1
    q.append(y)
q.append(0)
t=[0]
total=Q(0)
for j in range(n):
    for i in range(j*M,(j+1)*M):
        total=total+row(i,N,True)[2]/Q(N)
    word=rnd(total,n*H)
    assert ceil((total-Q(word,n*H))*Q(2*n*H))<=1
    t.append(word)
commands=[(74*q[j+1]-73*q[j],t[j+1]-t[j]) for j in range(n)]
peak=max(abs(u) for u,v in commands)
rotation=max(abs(v) for u,v in commands)
print("peak words",peak,rotation)
assert peak<32*D and rotation<30*H
radial=F(235)/(F(314,100)**2*n*n)+F(1,2*D)
quadrature=F(sum(map(ceil,z)),24*N**3)
angular=F(21)/(F(314,100)**2*n*n)+2*(quadrature+F(1,2*n*H))
step=radial+6*angular
skew=(F(32,10)+radial)*6*angular/2
loss=step+skew+step**2/2
tail=1/(6*9*2**3*F(15,16)**2)+F(1,10**6)
residual=F(99,100)*(1-2*tail)*(1-F(8,100)**2/4)-F(1,100)-F(2,400)-4*loss
contrast=residual*F(99,100)*F(996,1000)**2
print("quadrature upper ppb",int(quadrature*10**9)+1,"map error upper ppm",int(loss*10**6)+1,"branch lower ppm",int(contrast*10**6))
assert contrast>F(94,100)
tv=[sum(abs(x[j]-y[j]) for x,y in zip(commands,commands[1:])) for j in (0,1)]
assert tv==[89654,6187]
jitter=rho=F(1,10**6)
assert F(rate.h,S)/(2*(1-rho))<F(105,100)**2
diff=F(105,100)*jitter*tv[0]/D+64*rho/(1-rho)
extra=diff+diff**2/2+jitter*tv[1]/H
degraded=contrast-4*extra
print("timing map addition upper ppb",int(extra*10**9)+1,"branch lower ppm",int(degraded*10**6))
assert degraded>F(94,100)
print("cell,drive_2048,rotation_1024")
for j,(u,v) in enumerate(commands):
    print(j,u,v,sep=",")
