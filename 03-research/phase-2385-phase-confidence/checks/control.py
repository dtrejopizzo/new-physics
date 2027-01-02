from fractions import Fraction as F
w=15
D=F(2,25)
v=F(77952581,320000000)
M=D*(w-F(1,w))
var=D**2*sum((abs(2*i+1-w)+F(1,2))**2 for i in range(w))/w
angle=2*D+4*M**3/(24*(1-var/2))
assert angle+1<F(157,100)
def bound(a):
    r=(2*a+a*a)/30
    return 2*r+r*r
V=(bound(4/(w*v*v))+bound(F(1,w)))/2
assert V<F('1.46')
V=F('1.46')
l=F(1,4)
p=60*((1+l*l*V/2)*(1-l*F('.923')+l*l*(1+V)/2))**55
assert 2*F('.923')**2-1<F('.707') and F('.707')**2<F(1,2)
print("angle upper milliradians",int(angle*1000)+1,"miss upper thousandths",int(p*1000)+1)
assert p<F('.072')
