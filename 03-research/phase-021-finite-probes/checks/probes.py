"""Legendre inputs, finite calibration transfer and incident protocol.
Exact rational arithmetic except directed square roots and print rounding.
"""
from fractions import Fraction as F
from math import factorial, isqrt


def check(condition, what):
    if not condition:
        raise ArithmeticError(what)


def root(x):
    check(x >= 0, "square root")
    S = 10**40
    return F(isqrt(int(x*S*S))+1, S)


def dec(x, places=16):
    def fixed(k):
        a,b = divmod(abs(k),10**places)
        return ("-" if k<0 else "")+str(a)+"."+str(b).zfill(places)
    y = F(x)*10**places
    return "["+fixed(y//1)+", "+fixed(-(-y//1))+"]"


def show(name,*xs):
    print(name,*map(dec,xs))


def family(j,n):
    m=2*n+1
    p=[F(1),F(j)]
    for l in range(1,m):
        p.append(((2*l+1)*j*p[-1]-l*p[-2])/(l+1))
    weights=[F(2*l+1,2) for l in range(m+1)]
    co=[x*w if l<=n else F(0) for l,(x,w) in enumerate(zip(p,weights))]
    for parity in (0,1):
        tail=[l for l in range(n+1,m+1) if l%2==parity]
        scale=-sum(co[parity::2])/sum(weights[l] for l in tail)
        for l in tail:
            co[l]=scale*weights[l]
        check(sum(co[parity::2])==0,"spectral endpoint")
    # Check actual moments against j^k, independent of projection formula.
    # int q^k P_l(q) dq = 2 k! / ((k-l)!! (k+l+1)!!).
    def df(x):
        z=1
        for a in range(x,1,-2):
            z*=a
        return z
    for k in range(n+1):
        check(sum(F(2*factorial(k),df(k-l)*df(k+l+1))*co[l]
                  for l in range(k%2,k+1,2))==j**k,"interpolation")
    norm=sum(x*x/w for x,w in zip(co,weights))
    # derivative coefficient at P_i
    dnorm=sum(2*(2*i+1)*sum(co[i+1::2])**2 for i in range(m))
    pi=F(22,7)
    err=(root(2*norm)*pi**(n+1)+(pi*abs(j))**(n+1))/factorial(n+1)
    return co,norm,err,dnorm


def tail_and_gain():
    # RC3 one-pair pooled J at tau=-141705/10^6. Upper endpoints.
    row=(148929667,-8362350,879585192,74153684)
    xx,xz,zz,yy=[F(m,10**11) for m in row]
    tail=F(229523,10**11)
    # x,z,y matrix [[a,b,0],[b,c,0],[0,0,h]]
    a,b,c,h=672,6,114,1348
    check(max(a+b,b+c)<h,"test norm")
    affine=2*(a+c+h)-((a*a+b*b)*xx+2*b*(a+c)*xz+(b*b+c*c)*zz+h*h*yy)
    check(affine>2134,"pooled comparison")
    v=F(133,1000)
    L=2/(1-v)+(1+v)/(1-v)**2
    check(L<4 and 4*root(2)<6 and 6+1/(1-v)<8,"linear witness")
    show("pooled dual and tail price",affine,h*h*tail)
    def bound(e,r):
        d=5*e+2*r
        row_error=16*r+24*root((1+2*e)*d)+F(12,5)*e+12*(3*e+2*r)
        return d,row_error,affine-h*h*(tail+F(4,5)*v*v*row_error)
    e,r=F(5,10**11),F(1,10**10)
    d,u,lower=bound(e,r)
    show("lock, one row, coefficient floor",d,u,lower)
    ceiling=F(213329743065,10**8)
    show("gain ceiling, target floor",1-lower/ceiling,F(99,100)*ceiling)
    check(lower>F(211685,100) and 1-lower/ceiling<F(771,100000),"one percent")
    for j in (8,9,10,11,12):
        _,_,z=bound(F(5,10**j),F(10,10**j))
        show("precision power "+str(j),z,1-z/ceiling)


def shots():
    # A conservative uniform range for all proposed incident functions.
    eta=F(4,5)
    b=28**2/eta
    var=F(201,100)*b
    check((root(2)+F(4,10**15))**2+F(1,10**11)<F(201,100),"variance bound")
    M=6*10**26
    N=4*10**24
    e=F(1,10**11)
    exponent=M*e*e/(2*(var+2*b*e/3))
    # A rational lower bound for exp by its positive series.
    def failure(x):
        return 1/sum(x**k/factorial(k) for k in range(80))
    main=80*failure(exponent)
    sys=F(1,10**29)
    good=eta*F(2,10**15)**2/F(2,5)**2+sys
    reject=7*N*good+main
    bad=F(1,10**23)-sys
    # When no events are observed the true unscaled leakage is tiny.
    leak=root(F(1,10**23)*b)+F(2,10**15)
    check(leak<F(1,10**10),"leakage norm")
    accept=7*failure(N*bad)+main
    show("sampling exponent, statistic failure",exponent,main)
    show("passed leakage norm, false reject, false accept",leak,reject,accept)
    check(reject<F(1,1000) and accept<F(1,10000),"finite confidence")
    shots=7*M+4*N
    print("total incidents",shots)
    show("ideal serial years",F(shots,10**10*31557600))


def main():
    n=28
    eta=F(4,5)
    for j in (-1,0,1):
        co,norm,err,dnorm=family(j,n)
        check(err<F(2,10**15),"approximation")
        if j:
            check(F(2369,100)**2<norm<562,"side cost")
        else:
            check(9<norm<F(307,100)**2,"center cost")
        show("mode "+str(j)+" norm squared, error times 1e15, rms upper ps",
             norm,err*10**15,100*root(dnorm/norm)/(2*F(314,100)))
        lo=eta*(1-err)**2/norm
        hi=eta*(1+err)**2/norm
        show("success bounds "+str(j),lo,hi)
    # JT4 magnitudes for residual probe bounds, rail 1 then rail 3.
    for side,center in [(F(184,1000),F(949,1000)),(F(267,1000),F(59,1000))]:
        lower=side*F(2369,100)-center*F(307,100)-1
        check(lower>F(2,5),"residual norm below")
    check(1+F(307,100)+F(268,1000)*24<28 and 24+F(307,100)<28,"norm above")
    for j in range(5):
        co,norm,err,dnorm=family(j,28+18*max(j-1,0))
        if err>=F(2,10**15):
            print("rejected outer trial",j,"degree",len(co)-1)
            co,norm,err,dnorm=family(j,50+25*(j-1))
        check(err<F(2,10**15),"outer retry")
        print("mode cost",j,"degree",len(co)-1,"norm squared digits",len(str(int(norm))),
              "error under 2e-15",err<F(2,10**15))
    tail_and_gain()
    shots()
    print("PASS")


if __name__=="__main__":
    main()
