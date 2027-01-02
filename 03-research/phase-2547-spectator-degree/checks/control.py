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
m=49664
def tail(d,q):
    assert d>0
    t=m*d*d/(4*(q+eps)+8*d/3)
    term=total=F(1)
    for j in range(1,81):
        term*=t/j
        total+=term
    return 1/total
q,R=g*S,g*2*z*F(99,100)/(6*p+1)
lo=F(7,22)
assert lo**2>F(101,1000)
W=F(965,1000)**9
C=F(259,1000)**9
t=F(6,1000)
null=8*tail(t*F(923,1000)-4*eps,q)
miss=tail(q*R*lo*(W-C)-4*eps-t,q)
risk=0
for Q,V,x in [(q,R/2,F(31,100)),(g*N,g*z,F(8,100))]:
    risk+=4*tail(Q*V*(W*(x-x**3/6)-C)-4*eps,Q)
for name,r in [('null',null),('miss',miss),('angles',risk),('miss or angles',miss+risk)]:
    print(name,'ppm upper',-(-r*10**6//1))
    assert r<F(1,20)
def reject(rows,threshold=t):
    # One row per standard visit (j,k,spectator bit,signed sum hit).
    counts={(j,k):97*comb(7,j)*comb(2,k) for j in range(8) for k in range(3)}
    a=b=0
    for j,k,r,y in rows:
        assert r in (0,1) and y in (-1,0,1)
        counts[j,k]-=1
        x,z=((1,0),(0,-1),(-1,0),(0,1))[(j+k)%4]
        a+=x*y*(-1)**r
        b+=z*y*(-1)**r
    assert not any(counts.values())
    return 4*(a*a+b*b)>m*m*threshold*threshold
for flag in (0,1):
    assert reject((j,k,0,flag*int((j+k)%4==0)) for j in range(8)
                  for k in range(3) for _ in range(97*comb(7,j)*comb(2,k)))==bool(flag)
# Stronger test of absolute transfer <= 1/25.
cut=F(83,10000)
weak=8*tail(cut*F(923,1000)-4*eps-q*R*(1+C)/25,q)
miss2=tail(q*R*lo*(W-C)-4*eps-cut,q)
for name,r in [('small transfer null',weak),('strong miss or angles',miss2+risk)]:
    print(name,'ppm upper',-(-r*10**6//1))
    assert r<F(1,20)
