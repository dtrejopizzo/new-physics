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
delta=F(1,5000)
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
tau=F(1,4000)
for a1,a2,amp in [(kp,kpp,10),(rp,rpp,13)]:
    print('command and slew ceilings',int(amp+tau*a1)+1,int(a1+tau*a2)+1)
    assert amp+tau*a1<40 and a1+tau*a2<700000
assert re.mag()<D('.0025') and (re-g*v/2).l>D('.0274')
assert s_min>F('.247')
R2=((F('.0025')+err+real)**2+(imag+F('.096')*err)**2)/((F('.0274')-real)**2+base**2)
theta=F('.05')
a1,a2,b1,b2=83000,4160,6500,340
assert all(j%4==0 for j in (a1,a2,b1,b2))
assert (a1+a2+b1+b2)*22+15*60*21<=2100000
variance=m*(F(1,a1)+theta**2/a2)+pilot*R2*(F(1,b1)+theta**2/b2)
lower=(qmin*F('.9')*s_min)**2/variance
print('squared ratio upper, local normalized floor',R2,int(lower))
assert lower>1585
# Separate balanced design for global risk
assert (f*g/2).mag()<D('.045')
assert (im/slope).l>D('.095')
assert (im/slope).h<D('.096')
assert F('.249')+err<F('.25')
assert F('.408')+err+real+F('.045')+err<F('.46')
assert F('.137')+real<F('.14')
assert (F('.0274')-real)**2+base**2>F('.034')**2
assert k*k*F('.10497161')<F('.093')
assert qmin>F('.092')
assert (F('.0025')+err+real)**2+(F('.096')*F('.249')+imag)**2<F('.026')**2
ms=(F('.093')*F('.46')+F('.001'))/2
mb=(F('.093')*F('.14')+F('.001'))/2
amin=F('.81')*F('.092')
for N in (94000,):
    assert N%16==0
    e1=4*ms/16000
    e2=4*mb/((N-16000)*F('.034')**2)
    risk=(e1+F('.276')**2*e2)/(amin*F('.247'))**2
    print('global risk ceiling in millionths',int(risk*10**6)+1)
assert lower>1593
assert risk<F('.0861')
assert 16000%8==78000%8==0
