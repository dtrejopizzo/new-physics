from fractions import Fraction as F
from itertools import product
def turn(t):
    return ((t*t-1)/(1+t*t),-2*t/(1+t*t))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def scale(k,x):return tuple(k*a for a in x)
def sub(x,y):return add(x,scale(-1,y))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def norm2(x):return dot(x,x)
def rot(r,x):return (r[0]*x[0]-r[1]*x[1],r[0]*x[1]+r[1]*x[0])
gmin=F(94,100)
assert F(47,100)/(1-F(53,100)*F(95,100))>gmin
assert 2*gmin*(F(98,100)**2+F(98,100))>F(36,10)
assert 4/gmin-1+16/gmin**2<22
count=0
for a,b,g,v in product(range(-4,5),range(-4,5),(F(95,100),F(97,100),F(1)),((F(1,10),F(1,12)),(F(0),F(1,10)),(F(0),F(0)))):
    x,y=[rot(turn(F(t,40)),v) for t in (a,b)]
    w=scale(F(1,2),add(x,y))
    u,z=[add(w,scale(g/2,sub(v,t))) for t in (x,y)]
    B=sub(add(u,z),scale(2,w))
    D=sub(u,z)
    assert norm2(B)+2*g*dot(w,B)==norm2(D)
    if norm2(v):
        G=(norm2(D)-norm2(B))/(2*dot(w,B))
        assert G==g and add(w,scale(1/G,B))==v
    count+=1
print("chord identities",count)
assert 2*(1+gmin**(-1)*2)*2+8/gmin<22
assert (1-F(686,1000))/4-F(1,10)/2>F(25,1000)
assert 9*F(1,5)**4<F(25,1000)
# Occupation and independent random phase collision
x=F(48,100)
p0=F(1,2)
g0=(1-p0)/(1-x)
c=F(984,1000)
k=F(7,10)
for i in range(101):
    t=1-(1-c)*F(i,100)
    g1=g0*(1+t)/(2*t)
    p1=1-(1-x)*g1
    assert F(47,100)<=p1<=F(53,100) and F(95,100)<=x/p1<=1
    assert g0-(1-g0)*t==t*(2*g1-1)
    assert F(65,100)<=(k+2*k*t*t)/3<=k
print("matched jitter laws",101)
assert c*c<F(97,100) and c>1-F(1,5)**2/2+F(1,5)**4/24
assert (k+2*k*F(97,100))/3==F(686,1000)
print("critical squared coherence",F(97,100))
print("counterexample h", (k+2*k*c*c)/3)
print("irreducible squared risk at radius .15",(F(15,100)*(1-c)/2)**2)
