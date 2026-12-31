from fractions import Fraction as F
x,y,z=F(3,5),F(3,10),F(1,10)
p=x+z
k=p*(x-z)/4
V=p*x+y*y
assert V==F(51,100) and k==F(7,80)
assert (6*(p/2)**2*y)**2 < k
a=F(3,14)
r=x+a
c=y-a
A2,B2=r*x,r*a
l2=B2*c*c/(A2-B2)**2
Y=c*A2/(A2-B2)
X2=A2*(1-l2)
assert 0<l2<1 and Y==F(2,15)
assert X2==F(217,450) and X2+Y**2+z**2==V
assert 36*X2*Y**2*z**2>F(1,20)**2
assert F(9,16)**2*32<16
t=F(1,100)
assert t<V/2
b=t/(4*V)
L=F(1,2)+3*t*t/(16*V)
lo=L-b**4/3
hi=L-t**3/(640*V**3)+t**4/(12*V**3)
assert lo>hi>F(1,2)
print("matched frame",x,y,z,"variance",V)
print("success threshold",(1+t)/2)
print("root separation at least",lo-hi)
print("squared separation exceeds",lo-hi)
