"""Physical Fisher units. Interval checks for the calibrated two-port estimator."""
from fractions import Fraction as F
p0=F(2,5)
I=F(2,3)*F(118861214,129833825)
A=F(2,3)*F(90945,100000)
assert A<F(779,1000)**2
width=F(1,5000)
r=F(3,10000)
assert 2*width**2<r*r
assert ((F(779,1000)+2*r)/(1-r))**2+20/(10**12*width**2)<I
# Reprice earlier one-port risk comparisons with a radial prior.
k=30
assert F(177,1000)**2>F(1,k+2)
inflate=1+F(177,3000)+F(6,5*k)
for a,limit in [(F(7,16),F(87,100)),(F(493,1000),F(97,100))]:
    ratio=(a*F(2,3)*inflate+F(4*k*(k+1),5000*(k-1)))/(F(2,3)*F(600787,10**6))
    print('one-port risk ratio upper',ratio)
    assert ratio<limit
class Box:
    def __init__(self,l,h=None):
        self.l=F(l)
        self.h=F(h) if h is not None else self.l
        assert self.l<=self.h
    def __add__(self,b):
        b=box(b)
        return Box(self.l+b.l,self.h+b.h)
    __radd__=__add__
    def __neg__(self):return Box(-self.h,-self.l)
    def __sub__(self,b):return self+-box(b)
    def __rsub__(self,b):return box(b)+-self
    def __mul__(self,b):
        b=box(b)
        z=[i*j for i in (self.l,self.h) for j in (b.l,b.h)]
        return Box(min(z),max(z))
    __rmul__=__mul__
    def __truediv__(self,b):
        b=box(b)
        assert b.l>0
        return self*Box(1/b.h,1/b.l)
    def __rtruediv__(self,b):return box(b)/self
def box(x):return x if isinstance(x,Box) else Box(x)
def certify(p,center=False):
    q=1-p
    G=H=J=D=V=0
    for R,S,i,j,w in [(0,0,0,0,q*q),(0,0,1,1,p*p),(F(1,2),F(39,10),1,0,2*p*q)]:
        a,b=F(1,4),F(3,4)
        norm=(1+a*R*R)*(1+b*S*S)
        m,n=[(t+a*R)*(t+b*S)/2 for t in (1,-1)]
        d=(m*m+n*n)/norm
        def response(x):return x/(1-x)*((i-x)*m+(j-x)*n)
        h=response(p0)/(p0*(1-p0)+p0*p0*d)
        u=response(p)
        deriv=((i-p)*m+(j-p)*n)/(q*q)-p/q*(m+n)
        c=p*q+p*p*d
        l=2*p*p/(q*q)*(i-p)*(j-p)*m*n/norm
        T=2*h*u/norm
        assert T.l>0 and l.l>0
        if i==j==1:
            assert d==F(1,2) and 2*m*n/norm==1-d
        else:
            assert (p*p*(1-d)-l).l>=0
        G+=w*T
        D+=2*w*h*deriv/norm
        H+=2*w*h*h*l/norm
        V+=2*w*h*h*c/norm
        J+=w*T*T
    if center:
        assert V.l==G.l==I and 4*H.h<I*I
    assert D.l>0 and (4*V/(G*G)).h<F(1317,200)<4/A
    assert (4*H-2*J+D*D*p*q/4).h<0
certify(Box(p0),True)
for i in range(-10,10):
    certify(Box(p0+F(i,100000),p0+F(i+1,100000)))
print('physical A upper',A,'B attained',I)
print('known loss B worst risk coefficient',4/I)
print('unknown p in [0.3999,0.4001]: asymptotic B upper 1317/200 < A lower',4/A)
