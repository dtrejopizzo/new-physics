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
h,j,k,o=map(bracket,[812431,22929,-106117,152678])
pii=I('3.14159265358979','3.14159265358980')
r=b/a
s=c-b*r
f=(a/(12*pii)).root()
g=b/(a*8*pii).root()
v=(s/(8*pii)).root()
aa=I('.5')-h/(2*pii*a)+ (f*f+g*g)/2
bb=I('.5')-(o-2*r*k+r*r*h)/(2*pii*s)+v*v/2
re=-(k-r*h)/(2*pii*(a*s).root())+g*v/2
im=j/(2*pii*(a*s).root())
q=I('.10497155','.10497161')
slope=f*v/2
from fractions import Fraction as F
assert im.l>D('.0238') and (im/slope).h<D('.096')
assert (aa+bb).h/2<D('.408')
assert ((aa+bb)/2-(f*f+g*g+v*v)/4).h<D('.137')
assert slope.l>D('.2486') and slope.h<D('.249')
delta=F(3,4000)
k=F('.94')
e=F('1.6')*delta
err=2*e+e**2
real=delta*F('1.6')**2*(1+F(10,6))
imag=delta*F('1.6')*2
base=F('.0238')-imag
s_min=F('.2486')-err
rho=(imag+F('.096')*err)/base
qmin=k*k*(F('.10497')-2*delta)**2/F('.10497')
m=(qmin*(F('.408')+err+real)+F(1,900))/2
pilot=(qmin*(F('.137')+real)+F(1,900))/2
n,r=86000,8000
info=(qmin*F('.9')*s_min)**2/(m/n+rho*rho*pilot/r)
assert (n+r)*22+7*60*21<=100000*21 and n%4==r%4==0
print('sea floor, ratio upper, load floor',base,rho,qmin)
print('information per gain floor',int(info))
assert base>F('.021') and rho<F('.123') and info>1680
# Conservative derivative norms
M=F('2.27')
assert M*M>2*F('1.6')**2
assert F('4.1')**2*(1-k)>1 and F('.079')**2<F('.10497')*(1-k)
h1=F(3,2)/delta
h2=6/delta**2
wp=M*h1+20
wpp=M*h2+2*h1*20+200
kp=F('4.1')*wp+500
kpp=F('4.1')*(wpp+50*wp)+150*kp
d0=F('.079')
rp=(h1+F('1.5'))/d0+F(13**3,2)
rpp=(h2+3*h1+F('7.25'))/d0+(h1+F('1.5'))/d0*F(13**2,2)+F(3,2)*13**2*rp
tau=F(1,1000)
for a1,a2,amp in [(kp,kpp,10),(rp,rpp,13)]:
    print('command and slew ceilings',int(amp+tau*a1)+1,int(a1+tau*a2)+1)
    assert amp+tau*a1<40 and a1+tau*a2<180000
# Independent clipped scale, known aperture constants.
for radius,cap in [(F(0),F('.000735')),(F('.01'),F('.000851')),(F('.05'),F('.002059'))]:
    u=rho+radius*F('.252')/base
    risk=(m/n+u*u*pilot/r)/(F('.9')**2*qmin*s_min)**2
    print('radius, conservative upper millionths',radius,1+int(risk*10**6))
    assert risk<cap
