"""A radius obstruction from the complete relaxed family and all real angles."""
from fractions import Fraction as F
from math import comb

def check(x):
    if not x:
        raise ArithmeticError("matrix volume")

h,s,u,e,c=map(F,[".00042",".000020",".421",".00005",".0511"])
R,rho=F('1.383'),F('.9065')
check(F('.792')*h*R+2*s>F('.0005'))
check(c>F('.05080') and c>F('.04993'))
# V4^2*(8/15) * 2pi / V10 = 32.
a,b=F(4,5),F(41,20)
t0=F(".005")
I=sum(comb(2,i)*comb(2,j)*(-a)**i*(-b)**j*(1/b**(i+j+2)-t0**(i+j+2))/(i+j+2)
      for i in range(3) for j in range(3))
scale=e*u/(h*c)
check(scale**2*(t0*t0+2-(a+b)*t0)<F("1.3828")**2)
check(32*I*scale**10>rho**10)
print("aligned continuum lower relative volume",32*I,"times scale^10")
# Upper from 24 first-row cuts. (V5^2 / (4 V10)) * (5pi/32)=4/3.
g=F(".04993")*(1-(F("3.142")/48+F(".024"))**2/2)-F(".000002")
check(g>0 and F(4,3)*(e*u*(1+2*s)/(h*g))**10 < F("1.04")**10)
print("all angular guards upper radius 1.04")
def Q10(t):
    x=t/2
    v=x/16
    check(0<v<2)
    term=total=F(1)
    for j in range(1,23):
        term*=-v/j
        total+=term
    p=1+x+x*x/2+x**3/6+x**4/24
    check(0<total-term<total)
    return p*(total-term)**16,p*total**16
for n in [75000000,79000000]:
    offset=8*n*h*h/10
    gap=max(Q10((F(i,20)+offset)*rho**2)[1]-
            (F(".95")*Q10(F(i+1,20)*R**2)[0] if i<440 else 0)
            for i in range(441))-F(".05")
    print(n,"ideal gap upper in 1e-9 units",int(gap*10**9))
    check(gap<F('-.00875') and (n<79000000 or gap<F('-.01738')))
print("PASS")
