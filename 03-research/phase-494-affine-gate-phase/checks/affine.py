from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**i/factorial(i) for i in range(40))
def sinlo(x): return x-x**3/6
U=F(1,10**6)
B=F(13,2)
L=F(96,100)*F(9999,10000)/F(592,10000)
M=F(1,1)/F(9999,10000)/F(592,10000)
assert M*F(1002,1000)/(L*F(953,1000))<F(111,100)
risk=F(3829+1246+946,10**6)+F(14,10**9)
for width,mean,angle,count in [(11600,127793,67,2),(15600,171860,78,1)]:
    x=width*U*B/2
    bias=F(11,100)*x/4/(1-x*x/2)
    assert bias< F(2,1000)
    y=mean*U*(1-x*x/2)*sinlo(angle*1000*U)
    V=width*U*17
    risk+=count*2*tail(39800*y*y/(2*(V+2*y/3)))
print("phase and scan risk upper millionths",int(risk*10**6)+1)
alpha=2*B*20800*U
# lower bounds on -cos and -sin from sector
assert sinlo(F(3,2)*F(314,100)-F(4342,1000))>F(35,100)
assert sinlo(F(3738,1000)-F(22,7))>F(35,100)
P=F(255587,10**6)*F(35,100)*(1-alpha**2/2)
threshold=F(27,1000)
err=F(22,1000)
assert P**2*(1-2*alpha)>(threshold+F(1415,1000)*err)**2
V=23200*U*17
miss=66*8*tail(19900*err**2/(2*(V+2*err/3)))
null=4*tail(19900*(threshold-F(208,100000))**2/(2*(1+2*threshold/3)))
print("witness miss, null, joint upper millionths",*(int(z*10**6)+1 for z in (miss,null,risk+miss)))
assert risk+miss<F(1,10) and null<F(2,100)
