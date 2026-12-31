from fractions import Fraction as F
eta,r=F('.99'),F('.02')
z=F(19,128)**4
margin=(eta/2-r)*(eta/2-F('.0032'))-F('.481')**2
gap=margin/eta**2
assert z<gap and z<F(1,2000)
radius=r/eta+4*z/(1-z)
info=2*99999/(eta**2*(1-z)**2*(F(1,4)-radius**2))+30/r**2
lower=3/info
c=4*F('.48')**2
upper=3*((1-c*c+4*c*c*F('.003')**2)/(8*33333)+(c*F('.0002'))**2)
assert upper/lower<F(54,100)
print('leakage',z,'gap',gap,'radius',radius,'lower',lower,'ratio',upper/lower)
