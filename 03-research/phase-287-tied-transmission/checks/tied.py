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
def price(i,j,k,a,b,c):
    L=(i+j)/2;R=(j+k)/2;T=(i+k)/2
    mu=A*L+B*R+H*(i+k+F('.6')*j)/N
    U=[add(mul(A*a,u),mul(a,Z)),add(mul(B*b,w),mul(b,Z)),mul(H*c*s/N,add(d,mul(-F(1,2),add(p,m))))]
    E=sum((abs(scaleY*sum(q[t]*l[o] for q,l in zip(U,D))-mu*int(t==o))+F('.00006'))**2 for t in range(2) for o in range(2))
    V=A*L*norm(u)+B*R*norm(w)+H/N*((T-c/2)*norm(d)+sum((T+c/2+F('.3')*j+l*z*(a-b))*norm(y)/2 for l,y in [(-1,m),(1,p)]))
    return E,V,mu
lo=list(map(F,['.793','.727','.935']))
eta=F('.85')
scaleY=F('.98')
for i,j,k in product([eta,F(1)],repeat=3):
 def bounds(x,y,l):return (l*(x if x==y else F('.92195')),(x+y)/2)
 best=0
 for a,b,c in product(bounds(i,j,lo[0]),bounds(j,k,lo[1]),bounds(i,k,lo[2])):
    E,V,mu=price(i,j,k,a,b,c)
    from math import isqrt
    rms=F(1+isqrt((2*v*E*10**24)//1),10**12)
    assert (rms+F('.00012')*mu)**2<=F('.0000421')*eta*mu+F('.000105')*(mu-eta)
    assert V<=F('2.053')*mu+F('.28')*(mu-eta)
assert F('.92195')**2<eta
assert F('.000024')+F('3.2')*F('.049')*F('.000407')+F('9.2')*F('.00000027')+F('.000026')*F('.035')<F('.00012')*eta
r=F('.000026')/eta
K=F('1.0003')
assert (1+r)/(1-r)**2*F(42001,42000)/(1-r-F(1,43350))**2<K
def tail(t):
    return 1/sum(t**i/factorial(i) for i in range(51))
V0=F('2.059')
z=4*scaleY**2/51000
assert F('.000105')/eta+z*(F('.28')/eta-V0)<0
upper=(K*(F('.0000421')+z*V0/eta)+4*v*tail(F(30)))/(1-2*tail(F('.01')/(2*v)))
print('upper in 1e-9 rad^2',-(-upper*10**9//1))
assert upper<F('.000224886')
