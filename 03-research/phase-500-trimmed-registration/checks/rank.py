from math import factorial
from fractions import Fraction as F
B=10**10
def up(q):
    return min(B,(q.numerator*B+q.denominator-1)//q.denominator)
def small(z,k):
    return sum(z**i/factorial(i) for i in range(k))
def tails(a,k):
    # upper and lower envelopes, a=1 delayed, a=2 reference
    hi=[B]
    lo=[]
    for x in range(0,261,5):
        t=F(x**3,10**6)*a
        if x:
            hi.append(up(small(t,k)/small(t*F(49990,50000),65)))
        u=F(1,5)+2*t
        lo.append(up(u**k/factorial(k)))
    return hi,lo
def calc(k,j):
    s=F(68,49990)/F('.028')/110
    def risk(x):
        shift=F(12*(x+4*j),28000)+F(1,20000)
        margin=(1-F(12,512)-shift)*F('.179')-F(1,512)-shift
        assert margin>0
        return up((F('2.24')*s+512*s*s)/margin**2)
    f=[risk(x) for x in range(0,261,5)]
    total=f[0]*B**2
    for a in (1,2):
        hi,_=tails(a,k)
        _,lo=tails(3-a,k)
        total+=(hi[-1]+lo[0])*B**2
        for i in range(1,len(hi)):
            for l in range(1,len(lo)):
                total+=(hi[i-1]-hi[i])*(lo[l]-lo[l-1])*(f[max(0,i-l+1)]-f[0])
    return total*10**6//B**3+1
for k in range(3,7):
    print(k,calc(k,6))
p=F(1,250000)
g=F('.8')*F(986,1014)**2/F('1.061')
assert (1-p)*50000*g*F('.96')*F('.9999')*F('.998')/F('.0592')/(6*300**2*10**6)>F(1,10**6)
assert F('1.001')**2/F('.998')/F('.9999')<F('1.01')
assert 50000*F('1.01')*15000**2/(3*10**18)<F(4,10**6)
assert 2*17*34*p/110<F(1,20000)
assert calc(3,6)<93000
assert (F(34,21)+F(21,34))*(1+34*p/F('10.5'))**2<F('2.24')
assert F('1.001')**2/(F('.998')*F('.9999')*F('.0592'))<17
