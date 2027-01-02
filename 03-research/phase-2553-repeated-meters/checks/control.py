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
live={0:F(1)}
wrong=cost=F(0)
for i in range(12):
    cost+=sum(live.values())
    nxt={}
    for j,wgt in live.items():
        for step,prob in [(0,F(3,100)),(-1,F(5,1000)),(1,F(965,1000))]:
            k=j+step
            if k==-3:wrong+=wgt*prob
            elif k<3:nxt[k]=nxt.get(k,0)+wgt*prob
    live=nxt
riskbit=wrong+sum(live.values())
print('per bit ppb upper',-(-riskbit*10**9//1),'cost milli upper',-(-cost*1000//1))
q=F(998,1000)**7*min(S,N)*F(255,256)
V=min(2*z*F(99,100)/(6*p+1),z)*F(98,100)*F(97,100)**2
V*=1-14*F(1,50)**2
eta=F(4,1000)**4+29*riskbit+cost*122*F(12,10000)**2/4
bias=4*eta/(q-eta)+F(1,200)+4*riskbit+4*(16+cost)*F(12,10000)**2/4
q-=eta
print('bias upper ppm',-(-bias*10**6//1))
short=4*tail((q*attempts-m)**2/(2*q*attempts))
def wedge(n,x):
    d=V*(x-x**3/6)-bias
    assert d>0
    return 2*tail(n*d*d/(4+8*d/3))
pilot=F(1,5)
train=2*wedge(1000,pilot)
angles=4*wedge(m,F(11,100))
cut=F(545,1000)
gap=V*(1-pilot**2/2)*F(707,1000)-cut-bias
assert gap>0
miss=2*tail(4500*gap**2/2)
false=2*tail(4500*(cut-F(1,2))**2/2)
for name,v in [('short',short),('alignment',train),('angles',angles),('miss',miss),('false',false),('combined',short+train+angles+miss)]:
    print(name,'ppm upper',-(-v*10**6//1))
    assert v<F(1,20)

# Symmetric prior, under true sign the oriented margin is an integer.
lower=(3-F(6,1+193**3)-(193**2+5)*riskbit)/F(96,100)
assert lower<F(25,8) and lower<=cost
print('isolated meter lower micro',int(lower*10**6))
