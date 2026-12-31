from fractions import Fraction as F
from math import isqrt
e=F(1,10**12)
def root(z):
    q=F(isqrt(z.numerator*10**24//z.denominator),10**12)
    assert q*q<=z<(q+e)**2
    return q
def lower(x,y,b,p,q,w):
    A,D,C=x*(1-x),y*(1-y),b-x*y
    t=root(A*D-C*C)
    u=root(w*w*A*p*p+D*q*q+2*w*p*q*(t+e))+e
    return (w*A*p*p+p*q*t)/u,(D*q*q+w*p*q*t)/u
x,y=F('.21575'),F('.172')
p=(16-15*F('.002'))/17
xi=F('.999')
P,Q=[xi*sum(v) for v in zip(lower(x,y,y,p,1-p,1),lower(x,y,y,1-p,p,1))]
assert P>F('.3991268') and Q>F('.3658258')
A,D,C=x*(1-x),y*(1-y),y-x*y
z=2*p*(1-p)*(root(A*D-C*C)+e)
total=xi*(root(A*p*p+D*(1-p)**2+z)+root(D*p*p+A*(1-p)**2+z)+2*e)
assert total-Q<F(".399127") and total-P<F(".365826")
R=F(8,17)
J=(1+xi*(1+2*R))/4-xi*((1+R)*y+2*R*(x-y))/2
for rho in map(F,('.005','.0051')):
    r=R+4*rho
    B=1+r-2*(J-2*rho)
    w=F('.81482644')
    y,b=F('.16294509'),F('.11693814')
    x=b+(B-(1+r)*y)/(2*r)
    assert 0<b<min(x,y) and x+y-b<1
    if rho==F('.005'):
        h,k,l=map(F,('2.3007283','3.0880904','-.7954129'))
        assert h*k>l*l
        a=h-2*(h*x+l*y)
        d=k-2*(l*x+k*y)
        bound=((h+k*w*w)/(h*k-l*l)+h*x*x+k*y*y+2*l*x*y+B*max(0,a/(2*r),d/(1+r),(a+d+2*l)/(1+r)))/2
        assert bound<w*(P-2*rho)+Q-2*rho
    else:
        assert F('.51')*(1+root(1-r*r)+e)<1
        y,b,w=F(".163277"),F(".117159"),F(".815501")
        x=b+(B-(1+r)*y)/(2*r)
        assert 0<b<min(x,y) and x+y-b<1
        i,j=lower(x,y,b,1,1,w)
        assert i>F('.399127')-2*rho and j>F('.365826')-2*rho
print('disjoint at .005 and feasible early lower targets at .0051')
