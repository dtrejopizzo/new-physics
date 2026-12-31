from fractions import Fraction as F
pi_hi=F(22,7)
pi_lo=F(314,100)
d=F(28,100)
noise=F(1,100)
lo=(1-noise)*(1-d*d/4)
gain=(1+lo)/2
ideal=F(112,100000)
risk=(ideal+(1-gain)**2)/gain**2
oracle=F(87,53915)
assert risk<F(138,100000) and oracle>risk*F(116,100)
assert F(7324,300000)<F(157,1000)**2
print('visibility floor',lo,'fixed gain',gain,'risk',risk)
# Allocate 8 percent common fractional area error and normalized caps
assert pi_hi*F(8,100)<d
assert 2*(pi_hi+d)<7 and 2*pi_hi*(pi_hi+d)<22
print('pulse: peak times duration below 7, slew times duration squared below 22')
bad=F(9,10)
floor=((1-bad)/2)**2
passive=F(199,100000)
assert floor>passive
print('blind risk floor',floor,'passive upper',passive)

