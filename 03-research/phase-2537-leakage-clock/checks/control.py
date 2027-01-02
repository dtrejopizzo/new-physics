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
def bounds(q,r):
    r*=g
    m=lambda i:F(comb(2*i,i),4**i)
    lo=sum(r**(2*k+2)*(m(k)-m(k+1)) for k in range(256))
    return (2*q*g*lo,2*q*g*(lo+r**512))
def show(name,L,H):
    print(name,int(L*10**6),-((-H.numerator*10**6)//H.denominator))
A=bounds(S,2*z*F(99,100)/(6*p+1))
B=bounds(N,z)
C=bounds(P,2*z*F(99,100)/D)
from itertools import product
from math import isqrt
moves=[(0,0,0)]+[(s*x,s*y,s*c) for x,y,c in [(1,0,1),(0,1,1),(0,0,2)] for s in (1,-1)]
freq=set()
for seq in product(moves,repeat=4):
    x,y,c=map(sum,zip(*seq))
    if not c:freq.add((x,y))
assert len(freq)==11 and (2,0) in freq and (-2,2) in freq
assert 2== -2+2*2
for i,j in [(1,1),(1,-1),(2,0),(0,2)]:
    for x,y in freq:
        for a,b in freq:
            for k in range(-38,39):
                m,l=x-a+k*i,y-b+k*j
                assert ((m+48*l)%257==0)==(m==l==0)
print("frequencies",sorted(freq))
def root(x):
    n=10**12
    return F(isqrt(x.numerator*n*n//x.denominator),n)
eps=F(1,25000)
def fit(name,qmin,rmax,lo1,hi1,lo2,hi2):
    err=2*(1+rmax)*F(76,100)**39/(F(27,100)*F(24,100))
    assert 1-rmax*rmax>F(27,100)**2 and rmax<F(76,100)*(1+F(27,100))
    scale=eps*4/root(qmin*min(lo1,lo2))
    L=(1-err)/(1+eps/qmin)*(1-scale)**2
    H=(1+err)/(1-eps/qmin)*(1+scale)**2
    show(name+' mean',lo1*L,hi1*H)
    show(name+' contrast',lo2*L,hi2*H)
    return lo1*L,hi1*H,lo2*L,hi2*H
vs=2*z*F(99,100)/(6*p+1)
vw=2*z*F(99,100)/D
pm=min(g*S*(1-g*vs)/2,g*N*(1-g*z)/2,1-g*(S+N))
wm=min(g*P*(1-g*vw)/8,1-g*P)
I=fit('Parity',pm,g*max(vs,z),*A,*B)
J=fit('Walsh',wm,g*vw,*C,C[0]/2,C[1]/2)
for i in (0,2):
    show('crossover '+str(i),I[i]/J[i+1],I[i+1]/J[i])
def wrap(j):return (j+128)%257-128
best=min((max(j,abs(wrap(48*j))),j,wrap(48*j)) for j in range(1,129))
assert len({best[1]*j%257 for j in range(257)})==257
print("Minimax cyclic step",best)
