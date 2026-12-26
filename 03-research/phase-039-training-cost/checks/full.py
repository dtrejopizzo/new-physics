"""Finite likelihood comparison at both original endpoints, exact rational bounds."""
from fractions import Fraction as F
from math import isqrt,factorial
from bisect import bisect_right

def check(ok):
    if not ok:
        raise ArithmeticError('full edge risk')

def lo(x):
    return F(isqrt(int(x*10**36)),10**18)

def hi(x):
    return lo(x)+F(1,10**18)

def up(x):
    return F(int(x*10**17)+1,10**17)

def exp_low(x):
    check(x>=0)
    return sum(x**j/factorial(j) for j in range(46))

def decay(x):
    # (1+x/2^12)^(-2^12) bounds exp(-x) above
    y=up(1/(1+x/4096))
    for j in range(12):
        y=up(y*y)
    return y

def cdf_lo(x):
    return 1-hi(2*x/F('3.14159265'))*sum((-x/2)**j/((2*j+1)*factorial(j)) for j in range(21))

a,U,price,cap=map(F,['.000393','.9580356','.015','.95818'])
m0=F('-.0418')
q=F('2.443')
delta=price*q/U
b0,b1,b2,b3,b4,b5=map(F,['1.415','1.214','1.63','2.8','9','110'])
D=a*a*U
c=F('.000013')
r=F('.03')
beta=F('.0099')
N=18284380
V=c+N*D
M=31
check(F('.958019')<=U+a*m0 and F('.958052')<=U-a*m0)
check(U+(price-a)*beta>=cap)
check(F('2.70')<V<F('2.71'))
check(74*a/(1-(74*a)**2)<r and delta<F('.039'))
check(1/(1-D/2)<F('1.00001'))
check(hi(F(2))*(F(10)/F('2.718')**1)**2*hi(F(10)/F('2.718'))+hi(F(2))*(10*(6/F('2.718'))*hi(6/F('2.718'))+15*hi(2/F('2.718')))<b5)
check(F(2)/lo(2*F('3.14159265')*F('2.71828'))<F('.484'))
check(F(8)*r/5/lo(2*F('3.14159265')*exp_low(F(3)))<F('.0043'))

# common majorant for the K and K' recursions
def derivative(v,p):
    s=lo(v)
    coef=(b0,b1,b2,b3,b4,b5)
    x,y,z,w,t=coef[p:p+5]
    t1=delta/2*(1+1/v if p==0 else x+z/v)
    t2=F('1.003')*a*F('6.3')/(6*U)*(F('.09')*(x+z/v)+(y+w/v)/s)*(1+F('.0061')/s)
    t3=D/8*(x+2*z/v+t/v**2)
    return up((t1+t2+t3)/s**p)

def grid(start,end,ratio):
    pts=[start]
    while pts[-1]<end:
        pts.append(up(pts[-1]*ratio))
    return pts

# Along the density induction S(h) is nonincreasing in h.
def density():
    pts=grid(F('.000025'),F('3'),F('1.055'))
    co=[derivative(t,0) for t in pts]
    su=[0]*len(pts)
    for i in range(len(pts)-1,-1,-1):
        w=pts[i]
        factor=F('1.00001')*hi(1+D/w)
        last=w+F('2.71')
        right=pts[i+1] if i+1<len(pts) else last
        own=(D+right-w)*co[i]
        rem=sum((min(last,pts[j+1] if j+1<len(pts) else last)-pts[j])*co[j]*su[j]
                for j in range(i+1,len(pts)) if pts[j]<last)
        check(factor*own<1)
        su[i]=up((F('.399')+factor*rem)/(1-factor*own))
    # A monotone envelope for intermediate scales, using pointwise domination by wider kernels.
    tail=[0]*len(pts)
    for i in range(len(pts)-1,-1,-1):
        x=su[i]*hi(pts[i])
        tail[i]=min(x,tail[i+1]) if i+1<len(pts) else x
    def bound(v):
        i=bisect_right(pts,v)-1
        return min(([su[i]] if i>=0 else [])+([tail[i+1]/lo(v)] if i+1<len(pts) else []))
    return bound

def verify():
    s=density()
    print("density x 1e6",*[int(s(F(z))*10**6)+1 for z in ['.00001','.0001','.001','.01','.1','1']])
    # Group decreasing-power and exponential envelopes on [l,h].
    def costs(l,h):
        def sm(z):
            return up(s(z*l)/lo(V-D-(1-z)*h if z<=1 else V-D+(z-1)*l))
        fac=sm(F(1))
        def skew(q):
            x=3*q*lo(l)
            return up(F('.405')/lo(l)*decay(x/hi(F(2))+x*x/8)*sm(F(2)))
        cubic=a/U*(beta*skew(F(1))+q*skew(price/a))
        var=D/4*fac*(b0+b2/l)
        common=(h+D)*a*abs(m0)/(3*U)*s(l)/lo(V-2*D)*derivative(l,1)
        fourth=fac*(F('3.011')*b0+F('.24')*b1/lo(l)+b2/l)*(1+F('.0049')/lo(l))
        for z in (F('.05'),F('.15'),F('.3'),F('.5')):
            p=(1-z)*l
            t=sm(z)*(F('3.011')*(1+F('.0049')/lo(p))+F('.24')*(F('.8')/lo(p)+F('.006')/p)+F('.484')/p+F('.0043')/(p*lo(p)))
            fourth=min(fourth,t)
        fourth*=F('1.005')*a*a*M/(12*U)
        return list(map(up,[var,common,cubic,fourth]))
    pts=grid(c,V,F('1.025'))
    pts[-1]=V
    sums=[0]*4
    count=0
    def first(v):
        t=(v-c)/D
        return -(-t.numerator//t.denominator)
    for l,h in zip(pts,pts[1:]):
        weight=first(h)-first(l)
        count+=weight
        for i,b in enumerate(costs(l,h)):
            sums[i]+=D*weight*b
    check(count==N)
    sums[1]*=F("1.00001")
    eps=F("1.00001")*sum(sums)
    ans=cdf_lo(V)-decay(V/2)*eps
    print("cost x 1e9",*[int(z*10**9)+1 for z in sums],"epsilon",int(eps*10**9)+1)
    print("N",N,"lower twice fair x 1e10",int(ans*10**10))
    check(ans>F(".1"))
    print("PASS")

if __name__=='__main__':
    verify()
