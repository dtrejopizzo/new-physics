from fractions import Fraction as F
from math import comb
# Polynomial basis mod x^4+x+1.
def mul(x,y):
    z=0
    while y:
        if y&1: z^=x
        x<<=1
        if x&16: x^=19
        y>>=1
    return z
def tr(x):
    y=0
    for i in range(4):
        y^=x
        x=mul(x,x)
    assert y in (0,1)
    return y
def dual(y):
    return sum(tr(mul(y,1<<j))<<j for j in range(4))
groups=[[(x,dual(mul(t,x))) for x in range(1,16)] for t in range(16)]
groups.append([(0,x) for x in range(1,16)])
assert len(set(sum(groups,[])))==255
for g in groups:
    for a,b in g:
        for c,d in g:
            assert bin((a&d)^(b&c)).count('1')%2==0
cols=[3,5,6,7,9]
words=[]
for i in range(17):
    p0=0
    for j,c0 in enumerate(cols):
        if (i>>j)&1: p0^=c0
    words.append(i*16+p0)
assert min(bin(x^y).count('1') for x in words for y in words if x!=y)>=3
assert 17*8<=7*20 and F(7*999,140000)<F(1,20)
failure=8*comb(17,9)*F(1,100)**9
print('classes',len(groups),'offline error per shot at most',failure)
for D,q in [(16,F(1,10))]:
    K=D+2
    a=F(D,D*D-1)
    assert q>a and q*100==int(q*100)
    assert (q/a)**int(100*q)*((1-q)/(1-a))**int(100*(1-q))>2
    assert F(4,270)*F(1,2)**(16*K)<F(1,200)
    assert 96*K-192>=64*K
    assert F(1,4**(8*K))+F(1,2**64)<F(1,10**18)
    B={4:30,8:39,16:51,32:71}[D]
    inv=F(85,10)
    assert inv**2*F(14,1000)>1
    assert inv**2*2*K<=B**2
    slope={4:21000,8:45000,16:103000,32:275000}[D]
    assert (slope-F(B**3,2)-F(B,2000))>0
    assert (slope-F(B**3,2)-F(B,2000))**2>inv**2*2*K*(32*K+F(44,7)*(K-1))**2
    print('D',D,'drive',B+F(slope,1000))
    delta=F(1,2500)
    p=F(197,200)*(F(199,200) if D<32 else F(1,2))
    assert 1-(1+delta)**2+1-p>F(1,60)
    noise=60*K*(delta+F(1,10**9))**2
    r=delta*(2+delta)
    h=p/F(100)+r
    s=(p-r)**2-h*h
    eta=(1-noise)*F(1993,2000)*(1-36*F(1,100)**2)*s
    contrast=1-2*(h*h+noise)/eta
    assert 0<contrast<1
    N=100000
    blocks=100
    n=N//(4*blocks)
    P=F(1)
    eps=F(51,1000)
    v=contrast*F(998,1000)
    low=v*v*(1-F(1,800))
    mid=(1+low)/2
    empty=(1-eta)**n
    J=1/((n+1)*eta)+3/((n+1)*(n+2)*eta**2)
    # 1/k <= 1/(k+1)+3/((k+1)(k+2))
    A=F(29,25)
    assert (F(76,1000))**2>2*eps**2 and (1+F(76,1000))**2<A
    sd=F(46,10000)
    assert sd**2>=2*eps**2/n
    C=F(21,10)
    T=1+sd**2+A*(1-low+C*sd)
    var=2*T*J+2*(2-low)*J**2+C**2*sd**2
    assert A<F(11,10)**2
    cost=N*P/4
    hi=cost*(var/(blocks*mid**2)+((1-low)/(2*mid))**2+16*blocks*empty+4*N*failure)
    lo=cost*4/(N*q*F(8,7)+1536)
    print('N/4 scaled upper ceil ppm',int(hi*10**6)+1,'lower floor ppm',int(lo*10**6))
    assert hi<lo
    assert 25*hi<8*lo
    if D in (8,16):
        m=D//4
        am=m*a
        qm=F(31,100)
        assert qm>am and (qm/am)**31*((1-qm)/(1-am))**69>2
        lm=cost*4/(N*qm*F(8,7)+1536)
        print('full input memory',m,'lower floor ppm',int(lm*10**6))
        assert hi<lm
