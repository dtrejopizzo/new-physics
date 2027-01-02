from fractions import Fraction as F
from math import factorial
def expup(t):
    assert t<10
    return sum(t**k/F(factorial(k)) for k in range(41))+2*t**41/factorial(41)
b=F(7,2);c=b*b/2
e=F(38,1000);h=F(45,10000);w=b/90+e
a=F(3,100);l=a/2
assert h+a<e and b-90*(a+h)**2/(2*e)>2
g=F(65,10**7);z=g/2
def weak(t,r):
    assert r*r<t
    return z*(F(3465,1000)/(t*r)+c*F(1096,1000)/r+31**2*F(174,1000))
# lower bound on sqrt needed in denominator
assert F(3465,1000)**2>12 and F(1096,1000)**2>F(6,5)
assert F(174,1000)**2>a
P=weak(a,F(173,1000));Q=weak(l,F(122,1000))
print('weak pre and post in billionths',int(P*10**9)+1,int(Q*10**9)+1)
assert P<F(3,1000) and Q<F(7,1000)
q0=z/F(173,1000)+a*(P+31**2*z*F(174,1000))+c*z*F(174,1000)
assert q0<F(14,100000)
q1=z/F(4,1000)+(31+c)*F(2,100000)
assert F(4,1000)**2<F(2,100000) and q1<F(2,1000)
assert expup(c*w)<F(100,62)
assert sum((96*l)**i/factorial(i) for i in range(6))>4
post=Q*F(5,3)/F(61,100)
assert post<F(2,100)
print('post norm millionths',int(post*10**6)+1)
assert F(61,100)-F(31,96)-post>F(26,100)
low=F(4,100)
assert P/low+c/2*(q0+P/c)*(expup(c)-1)/c<F(26,100)
assert expup(c/2+c*h)*(2+c)*(P/(c/2)+q0)<F(26,100)
assert P/(F(26,100)-low)<F(14,1000)
r=F(36,1000)
assert F(14,1000)+post+q1+g<r
prob=F(8,10)*2*r*r
J=100000*F(16,100)*prob/(1-F(78,100)**2)
risk=1/(J+(F(22,7)/F(35,100))**2)
print('nonvacuum cap billionths',int(prob*10**9),'risk lower billionths',int(risk*10**9))
assert risk>F(6,1000)
