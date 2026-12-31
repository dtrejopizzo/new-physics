from fractions import Fraction as F
mu=F(19,128)
N=50000
weight=F(5,4)*F(32,31)
eps=F(1,10000)
err=F(9,16)*F(1,4)**4/24
bias=F(5,4)*(err+weight*eps)
var=F(25,16)*weight**2
C=var/(F(9,10)*mu**2)
floor=10*bias**2/(F(19,10)*mu**2)
risk=4*(C/(N+1)+floor)
assert risk<F(11,100)**2
print("error",err,"weight",weight,"bias",bias,"risk",risk)
# each half reset, endpoint to center with zero velocity
g=4
speed=F(3,2)*F(3,4)/g+F(1,2)
acc=F(6,g*g)*F(3,4)+F(2,g)
assert speed==F(25,32) and acc==F(25,32)
print("speed times L",speed,"acceleration times L squared",acc)
