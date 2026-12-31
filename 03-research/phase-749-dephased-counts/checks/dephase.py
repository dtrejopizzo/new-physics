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
e=I('-.00032','.00032')
w=I('-.00137','.00137')
A=aa-(f*f+g*g)/2+w
B=bb-v*v/2+w
R=re-g*v/2+w
H=im+2*e
u,t,m,n=f+e,g+e,e,v+e
U=(u*u+t*t)/2
V=(m*m+n*n)/2
W=(u*m+t*n)/2
b=H*(u*n-t*m)
J=A*B-R*R-H*H+B*U+A*V-2*R*W+b*I('-.5','.5')
p=I('.092')*(A+U)
q=I('.092')*(B+V)
j=I('.092')*I('.092')*J
for z in [B-A,u*t,b,j,p-j,q-j,1-p-q+j]:print(z.l,z.h)
assert (B-A).l>D('.196') and (u*t).h<D('-.088')
assert b.l>D('.0115') and b.h<D('.0122')
assert j.l>D('.0008') and min((p-j).l,(q-j).l)>D('.035') and (1-p-q+j).l>D('.92')
from fractions import Fraction as F
gap=F('.092')**2*F('.0122')
eps=gap**2*(1/F('.0008')+2/F('.035')+1/F('.92'))/8
risk=(1-200000*eps)/4
print('risk lower',risk)
assert risk>F('.16')
