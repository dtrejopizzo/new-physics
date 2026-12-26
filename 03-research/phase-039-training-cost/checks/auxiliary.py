"""Rational witnesses for adaptive binary calibration with a retained reference."""
from fractions import Fraction as F
from math import comb,isqrt,factorial

def root(q):
    return F(isqrt(q.numerator*10**36//q.denominator),10**18)

def test(d,n,k,t=F(1,4),s=F(3,4)):
    def b(x):
        p=(1+(d-1)*x)/d
        return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k))
    a,bad=1-b(t),b(s)
    c=F(d-1,d+1)
    affinity=(c*root((1-t)*(1-s))+root((1+c*t)*(1+c*s)))/(1+c)
    return a,bad,affinity**(2*n)



def check(ok):
    if not ok:
        raise ArithmeticError("assisted calibration comparison")


def exp_low(z):
    return sum(z**j/factorial(j) for j in range(25))


for d,n,k in ((2,32,25),(3,21,15)):
    a,b,g=test(d,n,k)
    check(max(a,b)<F(".05") and g>F(".19"))
    print("dimension",d,"count",n,"cut",k,"errors up, affinity^2 down x 1e9",
          int(10**9*a)+1,int(10**9*b)+1,int(10**9*g))

# Hesse frame, close pair. FCO1 with simple outward bounds.
c,d,r=map(F,(".02",".0000002",".001"))
n=12300000
v=c+n*d
x=F("1.58")
check(x**2>v and exp_low(F(6))*c>v)
a=root(c)
check(d/a+2*(x-a)<4 and d/c+6<7 and d/a**3+2/a<15)
f=F("1.00001")
check(f**2*(1-r*r)**5>1)
coef=F(".797886")
check(coef**2*F("3.14159")>2)
area=x*sum((-x*x/2)**i/((2*i+1)*factorial(i)) for i in range(17))
overlap=1-coef*area-r*f*(F(".399")*r*4+F(".0807")*7)-F(".1")*d*19
check(overlap>F(".11"))
p=F(2,3)-F(1,3000)
check(p*(1-p)<F(".223") and n%3==0)
risk=1/exp_low(n*F(1,3000)**2/(2*F(".223")))
check(risk<F(".047"))
print("count",n,"bare sum lower, memory worst upper x 1e9",
      int(10**9*overlap),int(10**9*risk)+1)
print("PASS")
