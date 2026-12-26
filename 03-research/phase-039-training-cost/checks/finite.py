"""FDF2 and FDF4 arithmetic. Run with python3 -I -S -B finite.py."""
from fractions import Fraction as F
from math import factorial


def exp_lower(x, degree):
    return sum(F(x)**k / factorial(k) for k in range(degree+1))


def check(p):
    if not p:
        raise ArithmeticError("finite comparison failed")


def main():
    a=F(".000393")
    r=F(".00089")
    check(1-r*r>F(".9999996")**2)
    log2=2*sum(F(1,3)**k/k for k in range(1,14,2))
    check(F(".693147")<log2<log2+2*F(1,3)**15/15*F(9,8)<F(".693148"))
    check(exp_lower(13,20)*F(".000003")>1)
    check((1+F(".000009"))*(F(".5")-F(".000003"))>F(".5"))
    check(exp_lower(13,39)>421400 and exp_lower(18,39)>42140000)
    check(exp_lower(".254",3)*F(".776")>1)
    check(F(".7978")**2*F("3.14160")<2<F(".7979")**2*F("3.14159"))
    check(F("64.88")**2<4211<4214<65**2)
    N=50_000_000_000
    for k,u,l,n,m in [(2,545380,545457,16457600,16455700),
                      (5,545490,545556,16454300,16452700)]:
        d=a*a*u/10**6
        h=a*a*l/10**6
        check(1/(1+F(".9999996")-d)<F(".5000003"))
        check(F(".5000003")*d<h/2)
        check(F(".5000003")*d*n<F(".693142") and h*m/2>F(".693157"))
        check(N*(h-d)/2>F(".254"))
        for D,t,b,c,e,j in [(d,F(".1"),F("13.1"),21,F(".001"),13),
                            (h,F(".01"),F("18.1"),201,F(".00135"),18)]:
            V=t*t+N*D
            check(4211<V<4214 and D<F("8.43e-8") and D<r*r)
            check((130-D/t)**2>4*V)
            check(D/t**2+j<b and exp_lower(j,39)*t*t>V)
            check(D/t**3+2/t<c)
            check(F("1.00001")**2*(1-r*r)**5*(1-D/2)**2>1)
            error=F("1.00001")*(r*(F(".399")*r*130+F(".0807")*b)+D*(130+c)/10)
            check(error<e)
        print("edge",k,"d",d,"h",h)
    check(F(".995")*(F(".7978")/65*(1-F(1,4211))-F(".001"))>F(".0112"))
    check(F(".776")*(F(".7979")/F("64.88")+F(".00135"))/F(".99")<F(".0108"))
    print("PASS")


if __name__=="__main__":
    main()
