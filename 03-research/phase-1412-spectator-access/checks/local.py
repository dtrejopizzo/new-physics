from fractions import Fraction as F
r=F(-91,100)
P,A,B=(1+r)**2/8,(1-r*r)/8,(1-r)**2/8
Q=P+(B+3*A)/4
f=F(1,10)
def caps(t):
 def gain(w):return t*w*(1-w)/(1-w+2*t*w)
 J=Q+B*gain(F(1,4))+A*gain(F(3,4))
 n=101000*J
 return 1/(n*(1+f*f/(3*(1-f*f)))+F(484,49)/f**2),2/(n/(1-f*f)+12/f**2)
for t in [F(0),F(1,125),F(1,100),F(1,40),F(3,100),F(1)]:
 print(t,*(v*10**9//1 for v in caps(t)))
assert caps(F(1,125))[0]>F(69492,10**9)
assert caps(F(3,100))[1]>F(133580,10**9)
assert caps(0)[0]>F(70044,10**9) and caps(0)[1]>F(137192,10**9)
