from decimal import Decimal as D, getcontext
getcontext().prec=48
class I:
    def __init__(self,a,b=None):
        self.l=D(a)
        self.h=self.l if b is None else D(b)
    def __add__(self,r):
        r=iv(r)
        return pad(self.l+r.l,self.h+r.h)
    __radd__=__add__
    def __neg__(self):return I(-self.h,-self.l)
    def __sub__(self,r):return self+-iv(r)
    def __rsub__(self,r):return iv(r)+-self
    def __mul__(self,r):
        r=iv(r)
        x=[a*b for a in (self.l,self.h) for b in (r.l,r.h)]
        return pad(min(x),max(x))
    __rmul__=__mul__
    def __truediv__(self,r):
        r=iv(r)
        assert r.l>0
        return self*pad(1/r.h,1/r.l)
    def root(self):return pad(self.l.sqrt(),self.h.sqrt())
    def mag(self):return max(abs(self.l),abs(self.h))
def iv(x):return x if isinstance(x,I) else I(x)
def pad(a,b):
    assert max(abs(a),abs(b))<1000000
    return I(a-D('1e-35'),b+D('1e-35'))
def bracket(k):return I(k-1,k+2)/10000
a,b,c=map(bracket,[278837,-27350,86744])
r=b/a
s=c-b*r
pi=I('3.14159265358979','3.14159265358980')
q=I('.10497155','.10497161')
target=q*I(3).root()/4*(a/(12*pi)).root()*(s/(8*pi)).root()
def ramp(x):return 4*(x+(-x).exp()-1) if x>0 else D(0)
def sinc(x,k):
    y=k*x
    z,d=D(1),D(0)
    for j in range(24,0,-1):
        n=2*j*(2*j+1)
        d=-(2*k*y*z+y*y*d)/n
        z=1-y*y*z/n
    return pad(z,z),pad(d,d)
N=6000
ratio=D(0)
E=D(0)
J=X=Y=I(0)
lo=D(9)
hi=D(0)
speed=D(0)
A=I('.66').root()
B=I('-.54')/A
for i in reversed(range(N)):
    t=D(2*i+1)/(2*N)
    x=t-D('.6')
    h=ramp(t)-ramp(t-D('.25'))-ramp(t-D('.75'))
    w=h*(-E/2-h*h/(4*N)).exp()
    E+=h*h/N
    a1,d1=sinc(x,1)
    a3,d3=sinc(x,3)
    a4,d4=sinc(x,4)
    f=3*a3/(3*pi).root()
    g=8*x*a4*a1/(2*pi).root()
    df=3*d3/(3*pi).root()
    dg=8*(a4*a1+x*(d4*a1+a4*d1))/(2*pi).root()
    y=A*f+B*g
    z=g/A
    L=(y*y+z*z).root()
    ratio=max(ratio,h*h/w/L.l)
    lo=min(lo,L.l)
    hi=max(hi,L.h)
    speed=max(speed,(5-(f*dg-g*df)/(L*L)).mag())
    J+=L*w/N
    X+=(y*y-z*z)/L*w/N
    Y+=2*y*z/L*w/N
print('length range and speed at centers',lo,hi,speed)
assert lo>D('.69') and hi<D('1.51') and speed<D('5.61')
err=D(5000)/(24*N*N)+D(2)/(N*N)
upper=(J.h+err)**2/4
lower=((J.l-err)**2-(X.mag()+err)**2-(Y.mag()+err)**2)/4
print('achievable lower, physical upper, ideal slope lower',lower,upper,target.l)
assert E<D('.112')
assert lower>D('.016871') and upper<D('.016874') and target.l>D('.022607')
assert D('.9')*(target.l-upper)>D('.00515')
assert upper/target.l<D('.747')
print('center ratio, integral ceiling',ratio,J.h+err)
assert ratio<D('.662') and J.h+err<D('.260')
assert (D('.662')+D(17)/12000+D(2)/N**2)*D('.260')<D('.173')
from fractions import Fraction as F
P=F('.173')
Q=F('.113')
U=F('.016874')
K=F('1.02')
a=F('.044')
cap=F('.01577')
A=1/(1-Q)
c=F('.06')
assert A*(2*(U+a*Q)*K+Q*Q*K*K/4)<c
assert (U+a*P)**2/P/(1-P)<cap
assert cap*(1-2*P)-2*a*U-2*a*a*P>F('.008')
T=F('.09586')
assert 2*T/(1-T*T)<F('.194') and 1+4*T*T/(1-T*T)<F('1.038')
assert 1/(1-T)<F('1.107')
C=(2*A-1)*F('1.038')+(2*A-4)*a*a+4*a*(A-1)*F('.194')+c
L=(4-2*A)*a+F('.194')
B=A-(2*A*F('1.151')**2+c)/4
assert B>0 and C+L**2/(4*B)<F('1.50')
assert 2*A-c>0
def bins(n):
    for i in range(n):
        l=P*i/n
        h=P*(i+1)/n
        g=min(F('1.063'),U/l+a) if l else F('1.063')
        yield h,(g+K)**2*A,max(0,cap-h*g*g/(1-h))
n=326
rows=list(bins(n))
small=0
bad=[]
for i,(p,x,r) in enumerate(rows):
    for j,(q,y,s) in enumerate(rows[:i+1]):
        if p*q*(x+y-K*K+c)<=F('.008'):
            small+=1
        else:
            W=F('1.5')*p*q+U*U
            if q-P/n<F(".07"): W=min(p*q*(x+y-K*K+c),W+K*K*(p*q+U*U))
            if W>r+s and (W-r-s)**2>4*r*s:
                bad.append((i,j))
print('bins, first test, failures',n,small,len(bad),bad[:3])
assert not bad
assert (U/(F(5,3)-T)+2*a*U+a*a*P)/(1-P)<cap
assert 1/(1+T)-2*a>F('.824')
assert U/F('.07')+a<F('.286')
assert 2*A*(F('.824')-F('.286'))**2-F('.824')**2+c>0
assert 2*A*(F('.824')-F('.286'))>F('.824')
