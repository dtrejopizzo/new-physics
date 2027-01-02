from fractions import Fraction as F
p=F(2,1000)
g=F(1,2000)
w=p+g
q=F(3,1000)
E=41**2*p**3/3
z=F(335,10**6)
assert 41**2*p**3*F(22,7)**4/4*(p/w)**8*F(2,990)<z*z
assert E<F(22,10000)**2
assert (62*p)**3/2+40<41
assert 2*g==p/2 and w==5*g
assert F(22,7)/2*F(19,10000)<q
e=F(147,100000)
d=F(1,10000)
tail=F(6,10**6)
assert F(11,10000)+z+q*F(22,10000)+q*q+2*E<e
assert g*(F(100007,100000)*62*F(4,10**6))**2<tail**2
b=F(4835,10**5)*F(996,1000)-F(112,1000)*(F(18,10)*e+e**2)-F(18,10)*tail-2*e*tail-tail**2
V=F(7856,10**5)+F(64,100)*(e+d)+(e+d)**2
bias=(F(64,100)+2*e)*d+d*d
x=F(35,80)
assert V/50400<F(13,10**4)**2
risk=(V*(F(1,39600)+(1+x+x*x)/50400)+bias*bias+2*bias*x*F(13,10**4))/b**2
print('slope floor ppm',int(b*10**6),'risk upper billionths',int(risk*10**9)+1)
assert risk<F(2035,10**6)
