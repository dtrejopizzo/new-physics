"""Physical Fisher units. Interval checks for the calibrated two-port estimator."""
from fractions import Fraction as F
p0=F(2,5)
I=F(2,3)*F(118861214,129833825)
A=F(2,3)*F(90945,100000)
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
    # Estimator lambda times the two axis means divided by nominal information.
    m=5000
    if center:
        assert G.l==G.h==V.l==V.h==I
        assert 2-4*H.h/I**2>m*(F(1,lower_g)-1)**2
    ratio=G/I
    assert ratio.l>scale
    # lambda=g/scale for g in [lower_g,1]
    bias=max(abs(scale/lower_g-ratio.l),abs(scale-ratio.h))
    assert 4*H.h/I**2-2*ratio.l**2+m*bias**2<0
    assert 4*V.h/(I*scale)**2<F(657,100)<4/A
    # Fixed shrinkage for the unrestricted upper certificate.
    lam=F(987,1000)
    gain=lam*ratio
    assert gain.h<1 and gain.l>F(986,1000)
    assert 4*lam**2*H.h/I**2-2*gain.l**2+m*(1-gain.l)**2<0
    assert 4*lam**2*V.h/I**2<F(6387,1000)
lower_g=F(986,1000)
scale=F(99948,100000)
certify(Box(p0),True)
for i in range(-10,10):
    certify(Box(p0+F(i,100000),p0+F(i+1,100000)))
assert A*F(6387,1000)<4*F(984,1000)**2
print('5000 blocks: gain >= .986, B < 6.57 g^2/m, A >=',4/A,'g^2/m')
print('B fixed shrinkage < 6.387/m. Matching A requires absolute nominal gain < .984.')
# Unrestricted known-loss sufficient sample size by a radial prior.
a=F(77866,100000)
k=3000000
assert a*a>A
assert F(578,10**6)**2>F(1,k+2)
bound=a*a+(4*a+2*a*a)*F(578,10**6)+(4+8*a+3*a*a)*4*F(k+1,k*(k-1))
prior=F(4*k*(k+1),k-1)
assert bound+prior/9000000000<I
assert A+prior/5000>I
print('known loss, unrestricted: 9 billion blocks suffice')
slope=F(432,100)
assert 4*F(778,1000)+2*A>slope and F(778,1000)**2<A
for blocks,target in [(5000,F(899,1000)),(10**9,I)]:
    assert 27*slope**2>4*blocks*(target-A)**3
assert 4/F(899,1000)<F(6387,1000)
print('EF envelope with any regular prior fails against EF estimator up to one billion blocks')
