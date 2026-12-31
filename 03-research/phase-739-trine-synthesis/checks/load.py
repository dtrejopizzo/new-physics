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
def env(t):
    x=t-D('.6')
    def sinc(k):
        z=D(1)
        for j in range(24,0,-1):
            z=1-z*(k*x)**2/(2*j*(2*j+1))
        return pad(z,z)
    U=6*sinc(3)
    V=16*x*sinc(4)*sinc(1)
    return U/a.root(),(V-r*U)/s.root()
def ramp(x):return 4*(x+(-x).exp()-1) if x>0 else D(0)
N=6000
E=D(0)
J=[I(0),I(0)]
P=I(0)
for i in reversed(range(N)):
    t=D(2*i+1)/(2*N)
    u,v=env(t)
    h=ramp(t)-ramp(t-D('.25'))-ramp(t-D('.75'))
    w=h*(-E/2-h*h/(4*N)).exp()
    E+=h*h/N
    J[0]+=w*(u+v).mag()/D(2).sqrt()/N
    J[1]+=w*((u*u+v*v-u*v)/2).root()/N
    if i<1800:P+=(u*u+v*v)/(2*N)
q=I('.10497155','.10497161')
# Uniform absolute derivative allowances for midpoint integration
for j,cap in zip(J,[D('.941'),D('.574')]):
    assert (j.h+D(40)/(4*N)+D(4)/N**2)**2/q.l<cap
    print('overlap upper',(j.h+D(40)/(4*N)+D(4)/N**2)**2/q.l)
p=P.l-D('.3')*80/(4*N)
assert p>D('.2762')
print('early target',p)
for m in [D('.3')**3/3,D('.8')*D('.3')**5]:
    z=m/q.l
    assert z<p
    assert ((z*p).sqrt()+((1-z)*(1-p)).sqrt())**2 < (D('.936') if z>D('.08') else D('.837'))
    assert (z/p).sqrt() < (D('.558') if z>D('.08') else D('.260'))
    print('early detector',z,'mean fidelity cap',((z*p).sqrt()+((1-z)*(1-p)).sqrt())**2)
u,v=env(D('.66'))
x=D('.06')
def cos(k):
    z=D(1)
    for j in range(24,0,-1):z=1-z*(k*x)**2/(2*j*(2*j-1))
    return pad(z,z)
du=(6*cos(3)/a.root()-u)/x
def sin(k):
    z=D(1)
    for j in range(24,0,-1):z=1-z*(k*x)**2/(2*j*(2*j+1))
    return pad(z*k*x,z*k*x)
dv=((10*sin(5)-6*sin(3)-r*6*cos(3))/s.root()-v)/x
speed=5+I(3).root()/2*(u*dv-v*du)/(u*u+v*v-u*v)
assert speed.l>D('10.519')
assert (env(D('.3'))[0]+env(D('.3'))[1]).h<0<(env(D('.4'))[0]+env(D('.4'))[1]).l
print('speed lower',speed.l)
print('signs',[(env(D(t))[0]+env(D(t))[1]).l for t in ['.3','.4']])
