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
    E=sum((abs(sum(q[i]*l[j] for q,l in zip(U,D))-int(i==j))+F('.00005'))**2 for i in range(2) for j in range(2))
    V=A*norm(u)+B*norm(w)+H/N*((1-c/2)*norm(d)+sum((1+c/2+F('.3')+j*z*(a-b))*norm(y)/2 for j,y in [(-1,m),(1,p)]))
    return E,V
lo=list(map(F,['.793','.727','.935']))
for t in product(*[(x,1) for x in lo]):
    E,V=price(*t)
    assert 2*v*E<F('.005795')**2 and V<F('2.053')
e=F('.000001')
for x,y in [(D[0][0],F(1,2)),(D[0][1],F(3,2)),(D[2][0],2)]:
    assert (x-e)**2<y<x*x
for i,j in [(u,mul(-1,u)),(w,mul(-1,w))]+list(product([m,d,p,(0,0)],repeat=2)):
    assert norm(add(i,mul(-1,j)))<F('3.2')**2
assert max(map(norm,[m,d,p,u,w]))<F('5.2')
assert 30*(2*v)**3/36+6*2*F(".005")**2*(2*v)**2/4<F('.000015')**2
tau=F('.00033')
assert 8*v<F('.049')**2
bias=(F('.005795')+F('1.6')*F('.000015')+F('3.2')*tau*F('.049'))**2
def tail(t):
    return 1/sum(t**i/factorial(i) for i in range(51))
r=F('.1')
fail=2*tail(r*r/(2*v))
upper=(bias+4*(F('2.055')+F('5.2')*tau)*F(49001,49000)/51000+4*v*tail(F(80)))/(1-fail)
a,b,c=lo
assert 1+2*a*b*c>a*a+b*b+c*c
scale=F('1.005')
assert all(i*scale<=j for i,j in zip(lo,map(F,['.798254','.731652','.939890'])))
x,y=map(F,['.3916','1.1899'])
D=1/F('.939890')
S=D*D/2+(2*x-D)**2/6+2*y*y/3
lower=(S+2*D*y/F('1.733'))/(12750/scale**2+S/(2*v))-fail*(8*r*r+4*(r*r+4*v))
print('1e-9 rad^2: upper',-(-upper*10**9//1),'lower',lower*10**9//1)
assert upper<lower
plain=((F('.005795')+F('1.6')*F('.000015'))**2+4*F('2.055')*F(49001,49000)/51000+4*v*tail(F(80)))/(1-fail)
assert plain<F('.000195172')
print('zero extra variation upper in 1e-9 rad^2',-(-plain*10**9//1))
