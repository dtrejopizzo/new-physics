"""Exact arithmetic for the two-port receiver. DT supplies the Fourier bound."""
from fractions import Fraction as F
p,q=F(2,5),F(3,5)
I=F(563960,10**6)
assert 2*p/q==F(4,3)
upper=2*I/(1+I/2)
def trial(r,s,x,y):
    a,b=F(1,4),F(3,4)
    norm=(1+a*r*r)*(1+b*s*s)
    m=[(i+a*r)*(i+b*s)/2 for i in (1,-1)]
    d=sum(t*t for t in m)/norm
    z=(x*m[0]+y*m[1])**2/norm
    probs=(p*p*(1-d),p*q+p*p*d,p*q+p*p*d,q*q-p*p*d)
    assert min(probs)>0 and sum(probs)==1
    return d,z,2*z/(1+p*d/q)
equal=trial(0,0,F(1),F(1))
mixed=trial(F(1,2),F(39,10),q,-p)
lower=2*p*p*equal[2]+2*p/q*mixed[2]
assert equal[2]==F(3,2)
assert lower>F(915,1000) and upper<F(880,1000)
assert lower>F(26,25)*upper
print('equal normalized and mixed (d, squared response, adjusted response)',equal,mixed)
print('B attained, A upper, ratio lower',lower,upper,lower/upper)
