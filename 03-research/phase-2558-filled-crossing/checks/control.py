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
    assert isinstance(t,F)
    term=total=F(1)
    for j in range(1,81):
        term*=t/j
        total+=term
    return 1/total
m=5500
attempts=100000
def walk(margin,cap):
    live={0:F(1)}
    wrong=cost=F(0)
    for i in range(cap):
        cost+=sum(live.values())
        nxt={}
        for j,wgt in live.items():
            for step,prob in [(0,F(3,100)),(-1,F(5,1000)),(1,F(965,1000))]:
                k=j+step
                if k==-margin:wrong+=wgt*prob
                elif k<margin:nxt[k]=nxt.get(k,0)+wgt*prob
        live=nxt
    return wrong+sum(live.values()),cost
riskbit,cost=walk(3,12)
f,c=walk(2,8)
cols=[1,3,6,4,1,9,1,3,6,12,2,18,1,3,6,20]
assert sum(bin(j).count("1") for j in cols)==26
assert sum(bin(j).count("1")%2 for j in cols)==6
for k in (5,8):
    for word in range(1<<k):
        out=word+((bin(word).count('1')%2)<<k)
        assert all(bin(out^(1<<j)).count('1')%2 for j in range(k+1))
calls=24*c+(1+4*6*f*5)*cost
pulses=128*c+(2+4*6*f*26)*cost
fault=4*15*f*f+(1+4*6*f*5)*riskbit
h=F(12,10000)**2/4
overflow=0
for nominal,cap,limit in [(calls,24*8+21*12,57),(pulses,128*8+106*12,288)]:
    mean=nominal+cap*pulses*h
    print('mean upper milli',-(-mean*1000//1),'cap',limit)
    assert mean<limit
    overflow+=tail(2*200000*(limit-mean)**2/cap**2)
print('overflow ppm upper',-(-overflow*10**6//1))
q=F(998,1000)**7*min(S,N)
V=min(2*z*F(99,100)/(6*p+1),z)*F(97,100)
V*=1-14*F(1,50)**2
eta=F(4,1000)**4+fault+pulses*h
bias=4*eta/(q-eta)+F(1,200)
M=40
a=F(1,100)
loss=F(2,1000)
gain=1-M*(loss*(1+a)+(1-loss)*a*a/2)
V*=gain
print('gain lower ppm',int(gain*10**6))
# Exponential Markov with log(3)>1.09
assert 2*sum(F(1,2)**j/j for j in (1,3,5))>F(109,100)
saturation=4*attempts*tail(64*F(109,100)-40)
q-=eta
print('bias upper ppm',-(-bias*10**6//1))
short=4*tail((q*attempts-m)**2/(2*q*attempts))
def wedge(n,x):
    d=V*(x-x**3/6)-bias
    assert d>0
    return 2*tail(n*d*d/(4+8*d/3))
for x in (F(9,100),):
    risk=F(1,1000)+saturation+short+4*wedge(m,x)+overflow
    print('radius',x,'joint risk ppm upper',-(-risk*10**6//1))
    assert risk<F(1,20)

from itertools import product
moves=[(0,0,0)]+[(s*x,s*y,s*c) for x,y,c in [(1,0,1),(0,1,1),(0,0,2)] for s in (-1,1)]
D=set()
for seq in product(moves,repeat=4):
    a,b,k=map(sum,zip(*seq))
    if not k:D.add((a,b))
assert len(D)==11
a=F(1,100)
def exponent(i):
    return {0:0,1:(1-a)/4,2:(1-a*a)/2}[abs(i)]
bound=sum(tail(M*(exponent(i)+exponent(j))) for i,j in D if (i,j)!=(0,0))
assert F(314,100)/17>F(18,100)
upper=F(1,289)+attempts*bound/2+F(1,1000)
print('signal-only success ppm upper',-(-upper*10**6//1))
assert upper<F(1,10)
