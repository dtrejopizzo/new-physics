"""Adaptive overlap with an adjustable quadratic split. Exact arithmetic."""
from fractions import Fraction as F
from math import factorial, isqrt

def check(ok):
    if not ok:
        raise ArithmeticError('sharp comparison')


def low(x):
    return F(isqrt(int(x*10**32)),10**16)


def high(x):
    return low(x)+F("1e-16")


def tail(x):
    # x≥0. Upper Taylor polynomial on exp(-x²u²/2).
    check(x>=0)
    c=F(".797886")
    check(c*c*F("3.14159")>2)
    area=x*sum((-x*x/2)**i/((2*i+1)*factorial(i)) for i in range(17))
    check(1>c*area)
    return (1-c*area)/2


def lower(x):
    check(0<=x<=10)
    # Odd polynomial on x/8, then repeated squaring.
    v=F(1)
    for k in range(23,0,-1):
        v=1-v*x/(8*k)
    check(v>0)
    return F(int(v**8*10**12),10**12)


def main():
    n=27320000
    t,s,c,y,u=map(F,[".0001965",".000053",".0025",".753",".3958"])
    d=4*t*t
    a=(F(".377")/u)**2
    ks=[(F(r)/u)**2 for r in (".3915",".39195",".3914")]
    b=sum(ks)/3
    check(0<a<b<1 and max(ks)<F(".981"))
    r=F(".028")
    L=F(330)
    check(t/(low(s)-t)<r and s/(d*(1+r))-3>L)
    el=sum(y**i/F(factorial(i)) for i in range(12))
    eu=el+2*y**12/F(factorial(12))
    T=F(".05")*(1/el+eu/6)
    cost=0
    left=0
    totalh=0
    ends=".004 .006 .01 .016 .025 .04 .065 .1 .15 .22 .3 .36 .48 .64 .85 1 1.25 1.6 2.1 2.8 3.6 5"
    splits=".05 .065 .085 .115 .15 .19 .23 .28 .32 .36 .38 .4 .42 .46 .49 .52 .55 .58 .61 .64 .67 .70"
    h0=F(".977")*d
    h1=F(".997")*d
    for end,beta in zip(map(F,ends.split()),map(F,splits.split())):
        right=min(n,int((end-c)/h1))
        check(left<right and 0<beta<1)
        A=1+1/(4*beta*L)
        check(h0<=d*min(ks)*A<=d*max(ks)*A<=h1<F(".00000016"))
        h=d*max(ks)*A
        C=(F(".294")*A/(36*(1-beta)*L)+F(".179")*r*r/12)/(1-r*r)**2
        factor=F(1)
        if end<=F(".36"):
            z=F("1.74")*high(end)+end/2+F(".03")
            factor=min(factor,T/lower(z)/(1-high(F("1.02")*end)))
        factor=min(factor,F(".315")/lower(F(".52")*end))
        v=c+left*h0
        cost+=C*factor*h*(1/low(v)**3+2/h0*(1/low(v)-1/high(c+right*h0)))
        totalh+=A*d*(right-left)
        left=right
    check(left==n)
    time=F(".1")*h1**2*(1/low(c)+1/low(c)**3+
        2/h0*(high(c+n*h0)-low(c)+1/low(c)-1/high(c+n*h0)))
    total=0
    for k in ks:
        end=c+k*totalh
        z=high(end)
        total+=(el*tail(z+y/low(end))+tail(z-y/z)/eu)/3
    print("mean before costs x 1e12 >=",int(total*10**12))
    print("space, time x 1e12 <=",1+int(cost*10**12),1+int(time*10**12))
    gap=0
    stride=10000
    check(s>4*d*85 and lower(F("1.1"))+F("1e-11")<F(1,3))
    for j in range(stride,16000001,stride):
        L=c+(n-j)*h0
        H=c+max(ks)*(totalh-(j-stride)*d)
        M=F(".981")*d*j+F("1.1")/640
        K=lower(H/2+y*y/(2*L))/high(2*F("3.142")*H)
        survival=lower((1+y/L)*M+M*M/(2*L))
        tailbound=6*(lower(2*L+F(".8"))+F("1e-11"))**2
        inc=stride*d*(b-a)*K*max(0,survival-tailbound)
        gap+=F(int(inc*10**15),10**15)
    print("shared credit x 1e12 >=",int(gap*10**12))
    result=total-cost-time+gap
    print("mean x 1e12 >=",int(result*10**12),"ceiling x 1e12 <=",1+int(T*10**12))
    check(result>T)
    print("excludes",n)
    print("PASS")


if __name__=="__main__":
    main()
