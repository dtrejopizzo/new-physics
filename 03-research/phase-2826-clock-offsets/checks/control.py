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
q1=z/F(4,1000)+(31+c)*F(2,100000)
assert F(4,1000)**2<F(2,100000) and q1<F(2,1000)
assert expup(c*w)<F(100,62)
def elo(t):return sum(t**i/F(factorial(i)) for i in range(41))
assert F(50,48)>1+F(41,1000)
assert elo(96*l)>4
J=b**3/270+b*b*e/2-b*90*e**2/12+90**2*e**3/60
print('closing action',int(10**9*J)+1)
assert expup(J/2)<F(100,83)
X=F(82,100)
assert F(83,100)-q1>X
B=Q*F(5,3)/X
assert B<F(14,1000)
assert weak(F(11,1000),F(104,1000))/X+62/elo(F(96))<F(2,100)
j=F(31,96)+B
assert X-q1*j-j*j/2>F(76,100)
P=Q*F(5,3)
E=2*Q/3
q0=z/F(122,1000)+l*(P+E*expup(96*l)+31**2*z*F(174,1000))+c*z*F(174,1000)
print('q0',int(10**9*q0)+1)
assert P<F(115,10000) and E<F(46,10000)
assert 62/elo(96*a)<F(35,10)
# I = integral of transient forcing on the two-column equation
k=F(62*35,10)/(96*(96-c))
I=(E/96+k*(q0+P/c))/(1-k)
print('forcing',int(10**9*I)+1)
assert I<F(12,100000)
def low(m,n):
    return P/m+n*(q0+P/c+I)*(expup(c)-1)/c+I
for m,n in [(F(5,100),F(1)),(F(1),c/2)]:
    print('low',int(10**9*low(m,n))+1)
    assert low(m,n)<F(76,100)
high=expup(c/2+c*h)*(1+c/2+F(33,10))*(P/(c/2)+q0+I)
print('high',int(10**9*high)+1)
assert high<F(76,100)
assert 1+(c/2)**2<F(33,10)**2
assert P/(F(76,100)-F(5,100)-F(35,960))<F(18,1000)
assert F(18,1000)+F(35,960)+B+q1+g<F(72,1000)
assert F(20,1000)+F(3102,100)/96*b/F(979,100)+q1+g<F(14,100)
assert F(979,100)**2<96
r=F(14,100)
s=12*F(1,100)**2/100+576*F(1,100)**3/100
tv=F(4,5)*4*((F(56,1000)+2*s)*r*r+2*r*g)
risk=1/((F(22,7)/F(35,100))**2+100000*F(16,100)*tv/(1-F(78,100)**2))
print('TV upper and risk lower billionths',int(tv*10**9)+1,int(risk*10**9))
assert risk>F(44,10000)
