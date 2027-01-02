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
V*=F(97,100)
V*=1-14*F(1,50)**2
eta=F(4,1000)**4+fault+pulses*h
bias=4*eta/(q-eta)+F(1,200)
from math import factorial
depth=32
mu=F(22,7)
# Lowering-only bound, L squared = 8 pi < 100.
assert 8*mu<100
err2=100*mu**(depth+1)/factorial(depth)
assert err2<F(1,10**7)**2
links=range(-16,48)
freqs=[128*(2*j+1)+1 for j in links]
assert len(set(map(abs,freqs)))==64 and max(map(abs,freqs))<127**2
for v0 in freqs:
    solutions=[]
    for d0 in range(-126,127):
        if d0 and v0%d0==0 and (v0//d0-1)%128==0:
            j2=(v0//d0-1)//128-d0
            if j2%2==0:solutions.append((j2//2,d0))
    assert solutions==[(links[freqs.index(v0)],1)]
pi=F(22,7)
area2=F(3,2)*128*(3*pi/2)**2*pi/2
repeats=10**10
error=4*33*area2/repeats+F(1,10**7)
print('loop norm upper ppb',-(-error*10**9//1))
assert error<F(1,10000)
bias+=4*error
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
for name,v in [('short',short),('alignment',train),('angles',angles),('miss',miss),('false',false),('combined',short+train+angles+miss+overflow)]:
    print(name,'ppm upper',-(-v*10**6//1))
    assert v<F(1,20)

# Extra standard contrast events after the normal quota.
scan=2048
qc=F(998,1000)**7*N-eta
assert qc>F(1,5)
lack=tail((qc*attempts-m-scan)**2/(2*qc*attempts))
assert qc*attempts>m+scan
guard=F(1,100)
threshold=F(36,100)
bad=eta/qc
low=F(97,200)-guard-2*bad-2*error
high=F(1,4)+guard+2*bad
assert low>threshold>high
fp=tail(scan*(threshold-high)**2/2)
fn=tail(scan*(low-threshold)**2/2)
for name,v in [('rival false',fp),('scan miss',fn),('total miss',fn+lack+overflow+short+train+angles+miss),('either false',fp+false)]:
    print(name,'upper ppm',-(-v*10**6//1))
    assert v<F(1,20)
def passes(rows):
    assert len(rows)==scan
    score=0
    for s,t,y in rows:
        assert s in (-1,1) and t in (-1,1) and y in (-1,0,1)
        score-=s*t*y
    return score>=threshold*scan
assert passes([(1,-1,1)]*scan) and not passes([(1,1,0)]*scan)
# UV = -i VU on four levels, U|j> = (-i)^j |j>, V|j>=|j+1>.
for j in range(4):
    for s in (-1,1):
        for t in (-1,1):
            for scale in (1,2):
                assert (s*scale*j-s*scale*((j-t)%4))%4==(s*t*scale)%4
