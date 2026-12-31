from fractions import Fraction as F
R,t,c=F(2,5),F(3,5),F(4,5)
z=t+R*R*t*(1/c-1)
assert z==F(78,125) and z*z+R*R<1
assert t*t+c*c==1
error2=(t-z)**2+R*R*(1-c)**2
assert F(835,10000)**2<error2<F(836,10000)**2
print(R,z,t,c,error2)
