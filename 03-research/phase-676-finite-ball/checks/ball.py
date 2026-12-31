from fractions import Fraction as F
N=99072
n=96768//2
r=F(15,100)
g=F(5,36)
assert F(8,3)**2>7
assert 126*17<2304 and 2304*24<2**16
lower=1/(1/r**2+N*7*(1+r*r/F(3,5))/(2*62**2))
print('lower',lower)
for a in [F(0),F(1,100),F(2,100),F(3,100),F(4,100)]:
    bias=(F(11,36)*a+(F(1,90)+a*F(2,27))*F(2,5)/4)/g
    var=(F(35,2)+r*r/2+F(7,2)*a)/(2*n*g*g)
    t=F(7,10)
    risk=t*t*var+r*r*(1-t+t*bias)**2
    print(a,-(-10000*risk/lower//1))
