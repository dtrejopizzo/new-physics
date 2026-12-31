from fractions import Fraction as F
r, eta, b, top=F('.02'),F('.99'),F('.48'),F('.481')
d,eps=F('.003'),F('.0002')
N=99999
margin=(eta/2-r)*(eta/2-d-eps)-top**2
c=4*b*b
risk=3*((1-c*c+4*c*c*F(".003")**2)/(8*(N//3))+(c*eps)**2)
info=2*N/(eta**2/4-r*r)+30/r**2
lower=3/info
print('margin',margin,'upper',risk,'lower',lower,'ratio',risk/lower)
assert margin>0 and risk < F(181,10**8) and lower>F(336,10**8)
assert risk/lower < F(54,100)
