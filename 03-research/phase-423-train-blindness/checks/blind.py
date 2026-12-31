from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**20//x.denominator)+1,10**10)
c,a,S=F(2,5),F(4,5),114
pi=F(22,7)
K=pi*F(5,2)
def price(p,s):
    assert p>=2 and p%2==0
    filt=24*(pi**2/32)**9
    leak=(up(F(4*6*108,9*100*(p-1)**2))+up(F(3))*filt)**2
    eps=filt+K/27000+F(1,10**8)+(K*s)**2+F(75,16)*s*s+leak/2
    if c+2*eps>=F(41,100): return leak,None
    gain=(2*eps+up((c+2*eps)/100000))/c/a
    t=F(8,21)
    lam=(3+t+up((3+t)**2-8))/2
    scale=up(lam*45/29)
    err=scale*up(S*(c+2*eps)/(a*2222)+(2*eps*up(F(S))+up(F(2))*pi/4096)**2)+gain+up(t*F(2,10**8))/a
    return leak,((1+(2*eps/c+F(16,1000))/a)*err+F(25,10000))**2+2/F(27,10)**8+F(1,10**8)
for p in (20,24,28,30,32,40,60,120):
    for ppm in (1000,4000,6000):
        leak,bound=price(p,F(ppm,10**6))
        if bound:
            print(p,ppm,-(-bound*10**6//1))

# Integer Gaussian amplitudes after multiplying both packets by 2.
def mul(x,y):
    return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def conj(x):
    return x[0],-x[1]
def correlations(v,w):
    return [tuple(map(sum,zip(*(mul(conj(a),b) for a,b in zip(v,w[k:]))))) for k in range(3)]
v=[(1,0),(1,1),(1,0)]
w=list(map(conj,v))
assert [mul(t,conj(t)) for t in v]==[mul(t,conj(t)) for t in w]
assert correlations(v,v)==correlations(w,w)==[(4,0),(2,0),(1,0)]
cross=[mul(conj(a),b) for a,b in zip(v,w)]
assert cross==[(1,0),(0,-2),(1,0)]
floor=(2-2*F(4+4,16))/4
assert floor==F(1,4)
for p,ppm in ((120,1000),(24,4000),(32,6000)):
    _,bound=price(p,F(ppm,10**6))
    assert bound<floor
    print('period',p,'rms ppm',ppm,'guaranteed reduction basis points',(1-bound/floor)*10000//1)
