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
t=im/slope
p=q*(aa+bb)/2
b=q*slope
ideal=b.l**2/(p.h+D('.001')/D('.9'))/(1-D('.9')*p.l)
print('center magnitude',t.l,t.h,'ideal per gain',ideal)
print('nuisance eigenaxis', (aa-bb).l,(aa-bb).h)
print('real slope',slope.l)
T=D('.66')+(1+D('.54')**2)/D('.66')
H=(T+(T*T-4).sqrt())/2
print(H)
assert D('.09583')<t.l<t.h<D('.09586')
assert D('2.15236')<H<D('2.15237')
assert (aa-bb).l>D('.008') and slope.l>D('.24')
alpha=D('.044')
U=D('.016874')
target=ideal*D(99620)/100000
assert 99620+2*100+3*60==100000
worst=D(0)
for sign in [-1,1]:
    for i in range(10000,30000):
        l=D(i)/10000
        h=l+D('.0001')
        B=4*U/(2+l/D('2.15237')+D('2.15236')/h)
        R=(l+1/l)/2-sign*(t.h if sign>0 else t.l)
        S=(h+1/h)/2-sign*(t.l if sign>0 else t.h)
        worst=max(worst,B*max((sign-alpha*R)**2,(sign-alpha*S)**2)/R/(1-B*S))
P=D('.105')
end=(U+alpha*P)**2/P/(1-P)
tail=(U/(D(5)/3-t.h)+2*alpha*U+alpha**2*P)/(1-P)
worst=max(end,tail,worst)
print('end, tail, maximum per gain',end,tail,worst)
print('paid ideal per gain',target,'ratio',target/worst)
assert worst<D('.01577') and target>D('.01610')
# Symmetric subexperiment within the physical nuisance box.
delta=D('.01')
eta=D('.95')
d=D('.0005')
F=eta*D('.01577')/(1-alpha*delta)**4/(1-delta/(1-t.h))/(1-alpha*delta)*D('1.003')
C=p.h+d/eta+(alpha*delta**2*(b.h+alpha*p.h))/(1-alpha**2*delta**2)
G=eta*b.l**2/C/(1-eta*(p.l-D('.00001')))
phys=(1-delta**2*F/2)**100000
idealpair=(-delta**2*G*99620/2).exp()
print('physical affinity floor, ideal ceiling',phys,idealpair)
print('TV deficiency floor',((1-idealpair).sqrt()-(1-phys).sqrt())**2/4)
det=re*f*g/2-(aa-bb)*slope/2
assert det.h<D('-.0009')
assert alpha*delta**2*(b.h+alpha*p.h)/(1-alpha**2*delta**2)<D('.00001')
assert phys>D('.92668') and idealpair<D('.92526')
assert ((1-idealpair).sqrt()-(1-phys).sqrt())**2/4>D('.0000017')
