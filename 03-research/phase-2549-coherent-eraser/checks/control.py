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
m=95*512
n=100000-2*m
assert n==2720
def tail(t):
    term=total=F(1)
    for j in range(1,81):
        term*=t/j
        total+=term
    return 1/total
assert F(708,1000)**2>F(1,2)
gain=F(49,50)
assert 1-F(1,9)/6>gain
def reject(rows):
    assert len(rows)==n
    score=0
    for x,y,a,b in rows:
        assert x in (0,1) and y in (0,1) and a in (-1,0,1) and b in (-1,0,1)
        score+=(-1)**(x*y)*a*b
    return 100*score>=58*n
assert reject([(1,1,1,-1)]*n) and not reject([(0,0,0,1)]*n)
assert F(707,1000)**2<F(1,2)
alt=F(97,100)**2*F(707,1000)*(1+gain)/2-F(2,100)
false=tail(n*(F(58,100)-F(52,100))**2/2)
miss=tail(n*(alt-F(58,100))**2/2)
risk=0
for q,R,x in [(g*S,g*2*z*F(99,100)*gain/(6*p+1),F(15,100)),(g*N,g*z,F(8,100))]:
    d=q*R*(F(965,1000)**9*(x-x**3/6)-F(259,1000)**9)-4*eps
    assert d>0
    risk+=4*tail(m*d*d/(4*(q+eps)+8*d/3))
for name,v in [('false',false),('miss',miss),('miss or angles',miss+risk)]:
    print(name,'upper ppm',-(-v*10**6//1))
    assert v<F(1,20)
