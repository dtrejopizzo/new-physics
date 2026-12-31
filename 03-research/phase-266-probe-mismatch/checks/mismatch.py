from fractions import Fraction as F
n=16500
h,k,l,x,y=map(F,('2.796','3.425','-.932','.21053','.132'))
U=((h+k)/(h*k-l*l)+h*x*x+k*y*y+2*l*x*y)/2
w=F('1.981515')
def upper(N,p,K):
    assert 0<p<1 and K>N*p+1 and K<=N
    a=p.numerator
    b=p.denominator-a
    mode=int((N+1)*p)
    unit=10**35
    total=unit
    tail=0
    for step in (-1,1):
        lo=hi=unit
        for i in range(mode,0 if step<0 else N,step):
            c,d=(i*b,(N-i+1)*a) if step<0 else ((N-i)*a,(i+1)*b)
            assert c<=d
            lo=lo*c//d
            hi=(hi*c+d-1)//d
            total+=lo
            if i+step>=K:
                tail+=hi
    return F(tail,total)
def ceil(x):
    return -(-x.numerator//x.denominator)
size=0
miss=upper(100000,F('.49'),50501)
for j,b in enumerate(map(F,('.020','.025'))):
    N=(2+j)*n
    T=U+(1-j)*w*4/17
    K=ceil((N+n*(T+b))/2)
    size=max(size,upper(N,(N+n*T+2*N*F(".00035"))/(2*N),K))
    miss+=upper(N,(N-n*(T+F(".0497"))+2*N*F(".00035"))/(2*N),N-K+1)
    print('signs',N,'minimum positive count',K)
print('per million upper bounds',ceil(size*10**6),ceil(miss*10**6))
assert max(size,miss)<F(1,20)
from math import isqrt, factorial
def root(x):
    n=10**12
    a=F(isqrt(x.numerator*n*n//x.denominator),n)
    assert a*a<=x<(a+F(1,n))**2
    return a
h,k,l,x,y=map(F,('2.796','3.425','-.932','.21053','.132'))
R=F(8,17)
a=h-2*(h*x+l*y)
d=k-2*(l*x+k*y)
w=F('1.981515')
assert h*k>l*l and w>=max(a/(2*R),d/(1+R),(a+d+2*l)/(1+R))
U=((h+k)/(h*k-l*l)+h*x*x+k*y*y+2*l*x*y)/2
x,y=F('.21575'),F('.172')
A,D,C=x*(1-x),y*(1-y),y-x*y
p=(16-15*F('.002'))/17
q=1-p
z=2*p*q*root(A*D-C*C)
xi=F('.999')
S=xi*(root(A*p*p+D*q*q+z)+root(A*q*q+D*p*p+z))
B=(1+R)/2
J=(1+xi*(1+2*R))/4-xi*((1+R)*y+2*R*(x-y))/2
gap=S+w*J-U-w*B
m=F(".51")
e=F(1,10**12)
zu=z+2*p*q*e
assert S<xi*(root(A*p*p+D*q*q+zu)+root(A*q*q+D*p*p+zu)+2*e)<F(".764953")
for rho in map(F,('.00490','.00492')):
    r=R+4*rho
    B=1+r-2*(J-2*rho)
    y,b=F('.15073'),F('.11577')
    x=b+(B-(1+r)*y)/(2*r)
    assert 0<b<min(x,y) and x+y-b<1
    if rho==F('.00490'):
        h,k,l=map(F,('2.706','3.2142','-.86855'))
        assert h*k>l*l
        a=h-2*(h*x+l*y)
        d=k-2*(l*x+k*y)
        bound=((h+k)/(h*k-l*l)+h*x*x+k*y*y+2*l*x*y+B*max(0,a/(2*r),d/(1+r),(a+d+2*l)/(1+r)))/2
        assert bound<S-4*rho
    else:
        assert m*(1+root(1-r*r)+F(1,10**12))<1
        assert root(x*(1-x)+y*(1-y)+2*root(x*(1-x)*y*(1-y)-(b-x*y)**2))>F('.764953')-4*rho
print('disjoint at 0.00490, overlap at 0.00492')
