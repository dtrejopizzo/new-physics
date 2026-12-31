from fractions import Fraction as F
floor=196+F(1,4)-F(28**2,196-F(1,4))
lower=1/(100000/floor+10)
upper=F(73,4*62000)+F(26,4*38000)
solo=F(789,4*100000)
w=F(29,2)
balanced=1/(100000*(w*w+1)/(w*w-1)**2+10)
print(floor,lower,upper,lower/upper,solo,balanced)
assert floor>192 and lower>4*upper and balanced>solo>lower
equal=1/(200000/floor+10)
assert equal>2*upper
print('equal electron oracle lower',equal)
