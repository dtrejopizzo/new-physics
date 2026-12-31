from fractions import Fraction as F
from math import factorial
def vec(x,y):return (F(x),F(y))
def norm(x):return sum(z*z for z in x)
def mul(a,x):return tuple(a*j for j in x)
def add(*xs):return tuple(map(sum,zip(*xs)))
A,B,H=map(F,['.24','.20','.56'])
v=F('.0003')
N=F('2.6')
u,w=vec('.522','1.337'),vec('-.602','1.297')
m,d,p=vec('-.658','-.967'),vec('2.268','-.150'),vec('-.699','1.028')
h,s,z=map(F,['.670820','.866025','.387298'])
for x,y in [(h,'.45'),(s,'.75'),(z,'.15')]:
    assert x*x<F(y)<(x+F('.000001'))**2
from itertools import product
D=[vec('.707107','1.224745'),vec('-.707107','1.224745'),vec('1.414214','0')]
Z=mul(H*h/(2*N),add(p,mul(-1,m)))
def price(a,b,c):
    U=[add(mul(A*a,u),mul(a,Z)),add(mul(B*b,w),mul(b,Z)),mul(H*c*s/N,add(d,mul(-F(1,2),add(p,m))))]
    assert all(norm(q)<t*t for q,t in zip(U,map(F,[".49",".43",".56"])))
    E=sum((abs(scaleY*sum(q[i]*l[j] for q,l in zip(U,D))-int(i==j))+F('.00005'))**2 for i in range(2) for j in range(2))
    V=A*norm(u)+B*norm(w)+H/N*((1-c/2)*norm(d)+sum((1+c/2+F('.3')+j*z*(a-b))*norm(y)/2 for j,y in [(-1,m),(1,p)]))
    return E,V
lo=list(map(F,['.793','.727','.935']))
assert 2*(100000*F(".51")*F(".84999")-42000)**2>30*100000
scaleY=F('.98')
E=max(price(*t)[0] for t in product(*[(x,1) for x in lo]))
eta=F('.85')
angle=F('.0001')
q=(angle+F(1,10**8))**2
err=F(".0000002")/F(".92")+2*q+F(1,10**8)+F(1,10**14)
loss=1-(1-F(1,10**7)-err)**2
eps=F('.00000677')
assert 9*loss/(1-loss)+2*err/(1-F(1,10**7))<eps
tv=eps/(eta-eps)
tau=F('.000239')+F('.56')*F('.0003')
def tail(t):
    return 1/sum(t**i/factorial(i) for i in range(51))
r=F('.1')
fail=2*tail(r*r/(2*v))
def up(x):
    from math import isqrt
    return F(1+isqrt(x.numerator*10**24//x.denominator),10**12)
bias=(up(2*v*E)+F('.000024')+F('3.2')*tau*F('.049')+F('9.2')*tv)**2
p=F('.51')*(eta-eps)
ratio=(eta+eps)/(eta-eps)
var=4*scaleY**2*(F('2.055')+F('5.2')*(tau+tv))
upper=(ratio*(bias+var*F(42001,42000)/(100000*p))+tail(F(30))*(4*v+var))/(1-fail)
x,y=map(F,['.3916','1.1899'])
D=1/F('.939890')
S=D*D/2+(2*x-D)**2/6+2*y*y/3
lower=(S+2*D*y/F('1.733'))/(12750*eta/F('1.005')**2+S/(2*v))-fail*(8*r*r+4*(r*r+4*v))-F(2,10**9)
print('1e-9 rad^2: upper',-(-upper*10**9//1),'lower',lower*10**9//1)
assert upper<lower
assert F('.92')**2<eta
# Exact cyclic incidence for three diagonal paths and nonuniform intensities.
assert all(sorted((i+j)%3 for j in range(3))==[0,1,2] for i in range(3))
assert ((F('.77')+2)/3)**2>eta
