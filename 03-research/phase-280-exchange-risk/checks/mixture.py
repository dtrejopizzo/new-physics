from fractions import Fraction as F
from math import factorial
def vec(x,y):return (F(x),F(y))
def norm(x):return sum(z*z for z in x)
def mul(a,x):return tuple(a*j for j in x)
def add(*xs):return tuple(map(sum,zip(*xs)))
a,b,c=map(F,['.798254','.731652','.939889'])
A,B,H=map(F,['.24','.20','.56'])
v=F('.0003')
N=F('2.6')
u,w=vec('.522','1.337'),vec('-.602','1.297')
m,d,p=vec('-.658','-.967'),vec('2.268','-.150'),vec('-.699','1.028')
h,s,z=map(F,['.670820','.866025','.387298'])
for x,y in [(h,'.45'),(s,'.75'),(z,'.15')]:
    assert x*x<F(y)<(x+F('.000001'))**2
Z=mul(H*h/(2*N),add(p,mul(-1,m)))
U=[add(mul(A*a,u),mul(a,Z)),add(mul(B*b,w),mul(b,Z)),mul(H*c*s/N,add(d,mul(-F(1,2),add(p,m))))]
D=[vec('.707107','1.224745'),vec('-.707107','1.224745'),vec('1.414214','0')]
for x,y in [(D[0][0],F(1,2)),(D[0][1],F(3,2)),(D[2][0],2)]:
    assert (x-F('.000001'))**2<y<x*x
e=F('.000001')
assert all(norm(x)<y*y for x,y in zip(U,map(F,['.39','.31','.52'])))
for i in range(2):
 for j in range(2):
    lim=F('.137') if i==j==0 else F('.1842') if i==j else F('.0095')
    assert abs(sum(q[i]*l[j] for q,l in zip(U,D))-int(i==j))+F('.0003')<lim
assert 2*v*(F('.137')**2+F('.1842')**2+2*F('.0095')**2)<F('.00566')**2
assert 30*(2*v)**3/36+6*2*F(".005")**2*(2*v)**2/4<F('.000015')**2
bias=(F('.00566')+F('1.23')*F('.000015'))**2
V=A*norm(u)+B*norm(w)+H/N*((1-c/2)*norm(d)+sum((1+c/2+F('.3')+j*z*(a-b))*norm(y)/2 for j,y in [(-1,m),(1,p)]))
assert V<F('2.049')
def tail(x):
    return 1/sum(x**i/factorial(i) for i in range(51))
r=F('.1')
fail=2*tail(r*r/(2*v))
short=tail(F(80))
upper=(bias+4*F('2.051')*F(49001,49000)/51000+4*v*short)/(1-fail)
x,y=map(F,['.3916','1.1899'])
D=1/F('.939890')
S=D*D/2+(2*x-D)**2/6+2*y*y/3
assert F('1.733')**2>3
lower=(S+2*D*y/F('1.733'))/(12750+S/(2*v))-fail*(8*r*r+4*(r*r+4*v))
print('1e-9 rad^2: upper',-(-upper*10**9//1),'lower',lower*10**9//1)
assert upper<lower
