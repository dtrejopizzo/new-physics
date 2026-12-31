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
assert (aa+bb).h/2<D('.408') and (aa+bb).l/2>D('.406')
assert re.mag()<D('.003') and (f*g/2).mag()<D('.045')
assert D('.2486')<slope.l<slope.h<D('.249')
assert v.h<D('.58') and f.h<D('.861') and g.mag()<D('.104')
assert a.l>27 and r.mag()<D('.1') and s.l>D('8.4')
delta=F(1,4000)
# envelopes e_i <=1.6, derivatives <=6; unnormalized LCD envelopes <=1.
e=F('1.6')*delta
err=2*e+e*e
sea_real=delta*F('1.6')**2*(1+F(10,6))
sea_imag=delta*2*F('1.6')*6/6
assert err+sea_real<F('.003')
assert sea_imag+err/10<F('.001')
assert F('.2486')-err>F('.247')
assert (F('.045')+err)/(F('.2486')-err)<F('.20')
assert F('.406')-F('.003')-F('.2')*F('.006')>F('.401')
assert F('.001')/F('.401')<F('.0025')
# Transmission and bounds on rates.
k=F('.94')
assert (F('.10497')-2*delta)**2/F('.10497')*k*k*F('.98')>F('.09')
assert 2*F('1.6')**2/(1-k)<100
assert F('.10497')*(1-k)>F('.079')**2
assert 95000*22+120*21<=100000*21
d=F(1,900)
M=(F('.09')*F('.414')+d)/2
L=F('.0025')
variance=M*(1+L*F('1.415'))**2/92000+L**2*(F('.2')**2*M+d)/1500
lower=(F('.09')*F('.247'))**2/variance
print('entry error, real sea, imaginary sea',err,sea_real,sea_imag)
print('information per gain lower',lower,'integer floor',int(lower))
assert lower>2350
assert (im/slope).h<D('.096')
assert (F('4.6')/F('1.6'))**2<F('8.4')
assert (F('16.9')/6)**2<F('8.4')
assert 2*F('1.6')**2*4000**2<9100**2
assert (1-k)*F('4.1')**2>1
assert F('4.1')*9125+500<38000
assert F('4002')/F('.079')+F(13**3,2)<53000
assert lower/F(1579)>F('1.48')
