from fractions import Fraction as F
from math import comb,factorial
edges=[{i,(i+1)%6} for i in range(6)]
for i in range(6):
    assert not edges[i]&edges[(i+3)%6]
    assert edges[i]&edges[i-1]=={i}
assert sum(F(3**i,factorial(i)) for i in range(12))>20
def cdf(p):
    a,d=p.numerator,p.denominator
    return F(sum(comb(5000,k)*a**k*(d-a)**(5000-k) for k in range(11)),d**5000)
fp=1-cdf(F(".00052"))
fn=cdf(F(".00564"))
assert max(fp,fn)<F(".00009")
V=F(".00939")*F(20,17)
u,g,b,e=F(".616"),F(5,7),F(".1"),F(".004")
assert -F(".52")*F(".995")*b*b*u+F(".52")*b*e+F("6.76")*b*(g*b+e)*((g*b+e)**2+V)<0
risk=b*b-F(".26")*(F(".995")*u*u*b*b-2*u*b*e-e*e)+F("1.69")*((u*b+e)**2+V)**2
assert risk<F(".009549") and risk+F(".04")*F(".00054")<F(".009571")
D,R,X=map(F,(".12996",".171",".38"))
assert X**2==D/F(".9") and R**2>=25*X**4/18
lower=b*b*(1-D*(1+R+R*R/3+(2*X/3+3*R/2)/9)/4)
assert lower>F(".0095979")
print("upper parts per billion, false alarm and miss",int(fp*10**9)+1,int(fn*10**9)+1)
print("paid risk < .009571, full-mask lower > .0095979")
