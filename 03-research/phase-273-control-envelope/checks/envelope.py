from fractions import Fraction as F
from math import factorial
s,t,u=map(F,['.999','.96','.06'])
assert sum(F(7**i,factorial(i)) for i in range(30))>1000
assert max(t/s,u/s)<s
def Q(x):return x**3*(10-15*x+6*x*x)
for i in range(1000):
    l,r=F(i,1000),F(i+1,1000)
    d=1-s*Q(r)
    z=r*(1-l)
    assert 30*z*z<100*d
    assert 30*(d+15*z**3)**2<400**2*d**3
a,b=t/s-t,u/s-u
h=u/(t+u)
err=max((2-t)*b,u*a+2*h*((1-t)*b+(1-u)*a))/(t+u)
assert err<F('.00018')
tv=F('.00033')
R,eps=F('.11'),F('.0004')
c=list(map(F,['.940','.732','.798'])) # opposite i
L=[[((sum(c)-c[i]) if i==j else -c[3-i-j])/3 for j in range(3)] for i in range(3)]
T=sum(L[i][i] for i in range(3))
det=sum(c[i]*c[(i+1)%3] for i in range(3))/3
var=0
for i in range(3):
    col=[(T*(int(i==j)-F(1,3))-L[i][j])/det for j in range(3)]
    p=F(1,3)+F(2,27)*(3*c[i]-sum(c)+4*(eps+R*R))
    var+=F(9,4)*p*sum(x*x for x in col)
tail=1/sum(F(20**k,factorial(k)) for k in range(41))
upper=2*(var+F(3,2)*tv/min(c)**2)/25000+((2*R*(eps+R*R/3)+F("4.25")*tv)/min(c))**2+4*R**2*tail
print('1e-9 rad^2: upper',-(-upper*10**9//1))
assert upper<F(".000198527")
