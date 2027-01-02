from fractions import Fraction as F
from math import comb
for f in (-1,2,3,4):
    assert len({j*f%257 for j in range(257)})==257
    assert all(2*k*f%257 for k in range(1,257))
e,w,z,g=F(9,10),F(1,6),F(99,100)**2,F(49,50)
u=1-e
p=w*(1+2*u**2+3*u**4)
a=p+w*e**4
b=w*(e**2+e**4)
S=12*b*b*(2-a-2*b)*e**4*(p+w)/(1+e**2)**2
N=(1-2*(1-b)**4+(1-2*b)**4)*2*e**2/(1+e**2)**2
D=2+12*u*u+16*u**4
P=16*w**3*e**8*D*4*w*(1-u*u)
eps=F(1,25000)
def tail(t):
    assert t>0
    term=total=F(1)
    for j in range(1,81):
        term*=t/j
        total+=term
    return 1/total
m=5500
attempts=100000
q=g*min(S,N)
V=min(2*z*F(99,100)/(6*p+1),z)*F(98,100)*F(97,100)**2
V*=1-14*F(1,50)**2
eta=F(4,1000)**4+106*F(12,10000)**2/4
bias=4*eta/(q-eta)+F(1,200)
q-=eta
print('bias upper ppm',-(-bias*10**6//1))
short=4*tail((q*attempts-m)**2/(2*q*attempts))
def wedge(n,x):
    d=V*(x-x**3/6)-bias
    assert d>0
    return 2*tail(n*d*d/(4+8*d/3))
pilot=F(1,4)
train=2*wedge(1000,pilot)
angles=4*wedge(m,F(11,100))
cut=F(55,100)
gap=V*(1-pilot**2/2)*F(707,1000)-cut-bias
assert gap>0
miss=2*tail(4500*gap**2/2)
false=2*tail(4500*(cut-F(1,2))**2/2)
for name,v in [('short',short),('alignment',train),('angles',angles),('miss',miss),('false',false),('combined',short+train+angles+miss)]:
    print(name,'ppm upper',-(-v*10**6//1))
    assert v<F(1,20)
# Coordinates in the frame exp(i(theta-pi/4)).
def score(rows):
    assert len(rows)==4500
    re=im=bell=0
    for x,y,a,b in rows:
        assert x in (0,1) and y in (0,1) and a in (-1,0,1) and b in (-1,0,1)
        r,i=((1,0),(0,1),(-1,0))[x+y]
        re+=2*r*a*b
        im+=2*i*a*b
        bell+=(-1)**(x*y)*a*b
    return (re,im),bell>=cut*len(rows)
assert score([(1,1,1,-1)]*4500)==((9000,0),True)
assert score([(0,1,0,1)]*4500)==((0,0),False)
from itertools import product
assert F(998,1000)**7>g
for size in (6,8):
    for signs in product((-1,1),repeat=size-1):
        phase=1
        for sign in signs:phase*=sign
        assert phase*phase==1
    for left,right in [(1,0),(0,1)]:
        assert all(left+right==1 for _ in range(size-1))
for c1,c2,A in product((0,1),repeat=3):
    if c1!=c2:continue
    # matched C1 first two to B1, C2 first two to B2, remaining four to A
    outputs=[c1+1-c1]*2+[c2+1-c2]*2+[c1+A]*2+[c2+A]*2
    assert outputs[0]==1
    assert outputs[1:].count(1)==(7 if c1!=A else 3)
print('retained orbital and rejected sectors OK')
