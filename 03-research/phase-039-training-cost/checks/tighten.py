"""Replay the conditional endpoint comparison with a fixed heat-kernel majorant."""
from fractions import Fraction as F
from math import isqrt,factorial
def check(test):
    if not test:
        raise ArithmeticError("finite decision")
def lo(x):
    return F(isqrt(int(x*10**36)),10**18)
def hi(x):
    return lo(x)+F("1e-18")
def exp_low(x):
    check(x>=0)
    return sum(x**i/factorial(i) for i in range(51))
def normal(v,upper):
    slope=lo(2*v/pi1) if upper else hi(2*v/pi0)
    return 1-slope*sum((-v/2)**i/((2*i+1)*factorial(i)) for i in range(18 if upper else 17))
def atan(q):
    low=sum((-1)**j/F((2*j+1)*q**(2*j+1)) for j in range(10))
    return low,low+1/F(21*q**21)
pi0,pi1=map(F,("3.14159265","3.14159266"))
check(pi0<16*atan(5)[0]-4*atan(239)[1] and 16*atan(5)[1]-4*atan(239)[0]<pi1)
a,h,c,d=map(F,(".000393",".0004",".00002",".000000149"))
U=F(".956")
r=F(".03")
b0,b1,b2,b3,b4=map(F,("1.415","1.214","1.63","2.8","9"))
def constants():
    # Gaussian derivative ratio tests at critical squared abscissae and zero.
    check(hi(F(2))<b0 and 2/lo(exp_low(F(1)))<b1)
    check(4*b0/exp_low(F("1.25"))<b2)
    for i in (-1,1):
        t=(9+i*lo(F(57)))/2
        check(b0*hi(t+F("1e-17"))*(abs(t-3)+F("1e-16"))<b3*exp_low((t-F("1e-17"))/4))
        t=7+i*lo(F(22))
        check(b0*(abs(t*t-6*t+3)+F("1e-15"))<b4*exp_low((t-F("1e-17"))/4))
    check(3*b0<b4)
    check(a*74/(1-(74*a)**2)<r and a*a<d/F(".96"))
    check(a*F("2.443")/U<F(".00101") and F("0.0000165")/a<F(".042"))
    check(1/(1-d/2)<F("1.00001"))
    check(1/(1-r*r)**5<F("1.003")**2)
    check(1/(1-r*r)**7<F("1.005")**2)
    check(1/lo(1-d/h)<F("1.001"))
    check(r*2/lo(2*pi0)/4<F(".0061") and r*2/lo(2*pi0)/5<F(".0049"))
    J=list(map(F,("2.71","3.3","14","101","2502")))
    check(d/lo(h)+2*hi(J[0])<J[1])
    check(exp_low(J[2]-d/h)>1+100*J[0]/h)
    check((2+d/h)/lo(h)<J[3] and (1+d/h)/h<J[4])
    H=[x+F(".0061")*y for x,y in zip(J,J[1:])]
    L=F(".00101")/2*(J[0]+b2*J[2])
    L+=F("1.003")*a*F("6.3")/(6*U)*(F(".09")*b2*(H[0]+H[2])+b1*H[1]+b3*H[3])
    L+=d/8*(J[0]+2*b2*J[2]+b4*J[4])
    S=F(".49")
    check(1/lo(2*pi0)<F(".399") and F(".399")+F("1.002")*L*S<S)
    I=list(map(F,("2.8","3.38","24","1109")))
    check(exp_low(F("3"))>h/c)
    check(J[0]+h*(d/c+3)<I[0] and J[1]+hi(h)*(d/c+3)<I[1])
    check(J[2]+hi(h)*(d/c+2)/lo(c)<I[2] and J[3]+hi(h)*(1+d/c)/c<I[3])
    T=[x+F(".0049")*y for x,y in zip(I,I[1:])]
    C=S/lo(F("2.69999"))
    fourth=F("1.005")*a*a*107/U/12*C*(F("3.011")*b0*T[0]+F(".24")*b1*T[1]+b2*T[2])
    var=d/4*C*(b0*I[0]+b2*I[2])
    check(fourth+var<F(".000027"))
    check(2*hi(F(2))/3<F(".944") and b1/3<F(".405"))
    excess=a/U*F(".405")*C*F("2.443")*(F(".944")+d/lo(c)+hi(h)*(d/c+3))
    check(excess<F(".000122"))
    check(exp_low(F(".8814"))>1+hi(F(2)))
    check((F("1.7628")+d/lo(c*F("2.7")))/lo(1-d/F("2.7"))<F("1.765"))
    shift=a/U*F(".405")*F(".042")*(S*F("1.765")+C*hi(h)*(d/c+3))
    check(shift<F(".0000062"))
    print("density recursion, skew, fourth x 1e9",*[int(x*10**9)+1 for x in (L,excess,fourth+var,shift)])
def lower(n,I,k,shift):
    V=n*a*a*F(I)+c/k**2
    check(F("2.70")<V<F("2.71") and U<=F(I)<F(".96") and 1<=k<=10)
    eps=F("1.00001")*(F(".000149")/k**2+shift*F(".0000062")/k)
    ans=normal(V,False)-eps/exp_low(V/2)
    print("lower",n*k*k,I,k,int(ans*10**10))
    check(ans>F(".1"))
def free():
    n=18284320
    L=F(".9580579")
    check((F(".958041687")+F(".958074547"))/2-F(".0000002")>L)
    v=n*a*a*L
    check(F("2.7")<v<F("2.71"))
    r=3*a
    width=F(".00236")
    check(2*r/(1-r*r)<width)
    l,m=F(".0000014"),F(".00000047")
    check(r*r<l and width**2/12<m)
    check(1/(1-v/2*(l*12**2+m*12**4))<F("1.015"))
    core=F("1.015")*v/2/exp_low(v/2)*hi(2/(pi0*v))*(l/v+3*m/v**2)
    check(core<F(".00000013"))
    gap=F(".00054")
    check(a*F("1.43")>gap and a*F("1.47")/(1-r*r)<F(".00060"))
    check(F(".17")**2*(1-r*r)>F(".028"))
    fac=F(".028")*n*gap**2
    check(F(1,2)-F(".18")**2/24>F(".49") and F(".49")*fac>F(".073"))
    check(2*fac/pi1**2>F(".03") and 2*pi0/F(".0006")>10000 and hi(pi1/F(".03"))<F("10.3"))
    tails=1/exp_low(F(".073")*144)/(145*2*F(".073")*12)+1/(18*exp_low(F(2700)))+F("10.3")*6/10000**2
    tails*=2/pi0/exp_low(v/2)
    check(tails<F(".0000002"))
    ans=normal(v,True)+F(".00000033")
    print("upper",n,"all k",int(ans*10**10)+1)
    check(ans<F(".1"))
if __name__=="__main__":
    constants()
    free()
    lower(18306500,".95665",1,0)
    lower(18284350,".958036",4,1)
    lower(18284400,".95780",1,1)
