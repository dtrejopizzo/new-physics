from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**i/factorial(i) for i in range(36))
U=F(1,10**6)
r=F(986,1014)**2
M=F(1,1)/F(592,10000)/F(9999,10000)
L=F(96,100)*F(9999,10000)/F(592,10000)
e=860*U
assert 15*r*L*(16950-600)*U>F(374,100)
assert 15*M*17050*U<F(434,100)
assert (2*e+e*e)<F(2,1000)
assert M*(1+e)**2<17
risk=F(3829+1246+946,10**6)+F(14,10**9)
for width,err,angle in [(15600,10000,9),(23200,12000,7)]:
    mean=width*U*F(8,10)*r/F(1061,1000)*L*(1-F(3,10)**2/2-F(2,1000))
    V=width*U*17
    x=err*U
    theta=F(angle,100)
    assert (theta-theta**3/6)**2*mean**2>2*x*x
    risk+=4*tail(39800*x*x/(2*(V+2*x/3)))
    print("mean lower millionths",int(mean*10**6))
rad=F(4,100)
assert 2*F(28,1000)**2<rad**2
assert (F(34,100)-F(34,100)**3/6)*mean>2*rad
assert 3*F(314,100)-2*F(4342,1000)>F(68,100)
assert 2*F(3738,1000)-2*F(22,7)>F(68,100)
witness=8*tail(19900*F(28,1000)**2/2)
print("witness and joint upper millionths",int(witness*10**6)+1,int((risk+witness)*10**6)+1)
assert risk+witness<F(3,100)
