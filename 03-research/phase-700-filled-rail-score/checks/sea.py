from fractions import Fraction as F
from itertools import product
def sq(v):
    return sum(x*y/F(i+j+1) for i,x in enumerate(v) for j,y in enumerate(v))
def deriv(v):
    return [i*x for i,x in enumerate(v)][1:]
def reset(p,v):
    return [p,4*v,-3*p-8*v,2*p+4*v]
g=2*F('.25')/F('.24996')-1
for slope in range(-2,3):
    A=F(1,4)
    B=F(slope,4)
    l=F('1.1')
    blocks=[(2*l,[A-B*l,2*B*l]),(F(4),reset(A+B*l,B)),(F(4),reset(A-B*l,-B))]
    mass=sum(h*sq(v) for h,v in blocks)
    cost=sum(sq(deriv(v))/h for h,v in blocks)
    assert g**4*mass*cost<(4*F("3.14")*F(".14"))**2
    print(B,mass,cost)
# curvature via all vertices of the two conditional bins
R=F(3,4)
def mats(s):
    return [(k,k*s*(R+t)/2,k*R*t) for k,t in product([F(5,6),F(1)],[F(1,2),F(1)])]
for j in [187]:
    mu=F(j,1000)
    ok=True
    for m,n,(p,q) in product(mats(1),mats(-1),[(F('.3'),F('.3')),(F('.7'),F('.3')),(F('.3'),F('.7'))]):
        a,b,c=[p*x+q*y for x,y in zip(m,n)]
        if min(a,c)<mu or (a-mu)*(c-mu)<b*b:ok=False
    assert ok
print("curvature",mu)
D=F('.801')
C=D*F(15,4)/F('.19996')+3*D**2+D**3
weight=F(40,31)
for b in (25,30,40,240):
    eps=F('.000048')+C/b**3
    bias=F(5,4)*(F(3,32768)+weight*eps)
    V=F(25,16)*weight**2*F('1.14')
    risk=4*(V/(F(9,10)*mu**2*50001)+10*bias**2/(F(19,10)*mu**2))
    print(b,"MSE ppm ceiling",-(-10**6*risk//1))
    assert risk<F(".10")**2
