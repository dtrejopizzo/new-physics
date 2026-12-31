from fractions import Fraction as F
from math import isqrt, factorial
def root(x):
    n=10**12
    a=F(isqrt(x.numerator*n*n//x.denominator),n)
    assert a*a<=x<(a+F(1,n))**2
    return a
h,k,l,x,y=map(F,('2.796','3.425','-.932','.21053','.132'))
R=F(8,17)
a=h-2*(h*x+l*y)
d=k-2*(l*x+k*y)
w=F('1.981515')
assert h*k>l*l and w>=max(a/(2*R),d/(1+R),(a+d+2*l)/(1+R))
U=((h+k)/(h*k-l*l)+h*x*x+k*y*y+2*l*x*y)/2
x,y=F('.21575'),F('.172')
A,D,C=x*(1-x),y*(1-y),y-x*y
p=(16-15*F('.002'))/17
q=1-p
z=2*p*q*root(A*D-C*C)
xi=F('.999')
S=xi*(root(A*p*p+D*q*q+z)+root(A*q*q+D*p*p+z))
B=(1+R)/2
J=(1+xi*(1+2*R))/4-xi*((1+R)*y+2*R*(x-y))/2
gap=S+w*J-U-w*B
assert gap>F('.0497') and S>F('.764')
def tail(t):
    return 1/sum(t**i/factorial(i) for i in range(31))
for scale in (1,2):
    n=16500*scale
    miss=tail(45*F(scale))
    alt=miss
    null=0
    for j,b in enumerate([F('.022'),F('.027')]):
        null=max(null,tail(n*b*b/(2*(2+j))))
        g=F('.0497')-b
        v=2-S*S+j*(1-R*R)
        alt+=tail(n*g*g/(2*(v+2*g/3)))
    cap=F('.16') if scale==1 else F('.025')
    assert max(null,alt)<cap
    print(100000*scale,'attempts, each error below',cap)
