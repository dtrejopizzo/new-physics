from fractions import Fraction as F
lag=F(1,4)
transit=F(1,5)
tol=F(4,100000)
peak=F(1,4)+(1+transit/2)/2
speed=F(3,8)*peak+F(1,2)
acc=F(6,16)*peak+F(1,2)
assert peak==speed==acc==F(4,5)
assert peak+F(4,27)*2+lag*speed<F(13,10)
assert speed+lag*acc==1
gain=2*lag/(lag-tol)-1
phase=tol*speed+tol*speed/2
curvature=acc*gain+(speed*gain)**2
leak=curvature/240**2
assert F(3,2)**2>2
total=phase+F(3,2)*leak
assert total<F(1,10000)
print("phase",phase,"spill amplitude ppm ceiling",-(-leak*10**6//1))
print("combined ppm ceiling",-(-total*10**6//1))
mu=F(19,128)
weight=F(40,31)
bias=F(5,4)*(F(3,32768)+weight*total)
risk=4*(F(25,16)*weight**2/(F(9,10)*mu**2*50001)+10*bias**2/(F(19,10)*mu**2))
assert risk<F(11,100)**2
print("normalized MSE ppm ceiling",-(-risk*10**6//1))
dmin=transit-tol
norm=F(13,10)
action=F(102,10)*norm*F(15,8)/dmin
first=norm*F(15,4)/dmin
second=norm*30/dmin**2
error=curvature/120000**2+action*(second+first**2)/120000**2
assert error<leak
print("unitary comparison ppm ceiling",-(-error*10**6//1))
