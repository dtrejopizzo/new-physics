"""Finite endpoint decision. Prior certificates supply moments and the free groups."""
from fractions import Fraction as F
from math import isqrt, factorial

def check(ok):
    if not ok:
        raise ArithmeticError("endpoint risk")

def lo(x):
    return F(isqrt(int(x*10**32)),10**16)

def hi(x):
    return lo(x)+F("1e-16")

def exp_lo(x):
    check(x>=0)
    return sum(x**j/factorial(j) for j in range(51))

def overlap(v,upper):
    # FCO1 via the integral in FCO3. Two one-sided bounds for pi.
    slope=lo(2*v/pi_hi) if upper else hi(2*v/pi_lo)
    terms=18 if upper else 17
    return 1-slope*sum((-v/2)**j/((2*j+1)*factorial(j)) for j in range(terms))

pi_lo,pi_hi=map(F,("3.141592","3.141593"))
a=F(".000393")

def constrained():
    U=F(".95665")
    N=18298000
    D=a*a*U
    c=F(".0002")
    V=c+N*D
    m3,m4=F("2.4"),107
    r=F(".03")
    check(105+F("1.8")*U**2<m4 and 74*a<r)
    I1,I2,I3,I4=map(F,("3.3","9.52","142","5004"))
    check(D/lo(c)+2*hi(V)<I1)
    check(exp_lo(I2-D/c)>V/c)
    check((D/c+2)/lo(c)<I3 and (D/c+1)/c<I4)
    b0,b1,b2,b3,b4=map(F,(".399",".242",".399",".64","1.197"))
    check(1/lo(2*pi_lo)<b0 and 1/lo(2*pi_lo*exp_lo(F(1)))<b1)
    check(b0==b2 and 2/pi_lo<b3 and 3*b0==b4)
    check(1/(1-D/2)<F("1.00001"))
    check(1/(1-D/2)**2/(1-r*r)**5<F("1.003")**2)
    check(3*r*b0<F(".036"))
    check(2*hi(2*V)+D/lo(2*c)<F("4.7"))
    check(exp_lo(F("9.6")-D/(2*c))>V/c)
    check((2+D/(2*c))/lo(F(2))<F("1.415"))
    check((1+D/(2*c))/2<F(".5002"))
    check((F(2,3)+D/(2*c))/(2*lo(F(2)))<F(".236"))
    check(F(".036")*F("4.7")+b1*F("9.6")<F("2.5"))
    check(F(".036")*F("1.415")<F(".051") and b3*F(".5002")<F(".321"))
    check(b0*F("4.7")<F("1.9") and 2*b2*F("1.415")<F("1.13") and b4*F(".236")<F(".283"))
    p,s=map(F,(".000696",".0000000185"))
    check(F("1.003")*a*hi(m4/U)/6<p and F("1.00001")*D/8<s)
    rem=p*(F("2.5")*I1+F(".051")*I2+F(".321")*I3)+s*(F("1.9")*I1+F("1.13")*I2+F(".283")*I4)
    check(rem<F(".039"))
    check(2/lo(exp_lo(F(1)))<F("1.214"))
    check(exp_lo(F(".8814"))>1+hi(F(2)))
    check((F("1.7628")+D/lo(c*V))/lo(1-D/V)<F("1.764"))
    check(F("1.214")/3*(b0*F("1.764")+F(".039"))<F(".302"))
    scale=1/(12*(1-r*r)**3*lo(1-r*r))
    t1,t2,t3=map(F,(".102",".0049",".034"))
    check(scale*(3+12*r*r)*b0<t1 and scale*8*r*b1<t2 and scale*b2<t3)
    eps=F("1.00001")*(F(".302")*m3*a/U+a*a*m4/U*(t1*I1+t2*I2+t3*I3)+D*(I1+I3)/10)
    ans=overlap(V,False)-eps/exp_lo(V/2)
    print("constrained",N,"epsilon upper x 1e9",int(eps*10**9)+1,"twice fair risk lower x 1e9",int(ans*10**9),flush=True)
    check(ans>F(".100005"))

def free():
    N=18286500
    d=a*a*F(".958041")
    r=3*a
    width=F(".00236")
    check(2*r/(1-r*r)<width)
    check((1-r*r)*(1-(12*width)**2/12)>F(".99992"))
    gap=F(".00054")
    check(a*F("1.43")>gap and a*F("1.47")/(1-r*r)<F(".00060"))
    check(F(".17")**2*(1-r*r)>F(".028"))
    factor=F(".028")*N*gap**2
    check(F(1,2)-F(".18")**2/24>F(".49") and F(".49")*factor>F(".073"))
    check(2*factor/pi_hi**2>F(".03"))
    check(2*pi_lo/F(".0006")>10000 and hi(pi_hi/F(".03"))<F("10.3"))
    tails=1/exp_lo(F(".073")*144)/(145*2*F(".073")*12)+1/(18*exp_lo(F(2700)))+F("10.3")*6/10000**2
    tails*=2/pi_lo/exp_lo(N*d/2)
    check(tails<F(".0000002"))
    ans=overlap(F(".99992")*N*d,True)+F(".0000002")
    print("free",N,"twice minimax risk upper x 1e9",int(ans*10**9)+1)
    check(ans<F(".099997"))

if __name__=="__main__":
    constrained()
    free()
    print("PASS")
