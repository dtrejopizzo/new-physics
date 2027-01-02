from fractions import Fraction as F
from math import factorial
T=F('.01')
E=1/sum(F(5)**j/factorial(j) for j in range(40))
r=4*(12*T*T*E+576*T**3*E)
angle=F('1.5')*r/(F('.111')-r)
cost=F('.8')*(F(88,7)*T*T/F('2.44')+r/2)
m=cost+4*angle
k=(F('.8')*(F('.1111')+r))**2/4
I0=4*k/(F('.36348')-m)
curv=k/(k+(F('.01361')-m)*(F('.6228')-m))
assert m<F('.01361') and 0<curv<1
g=F('.0000065')
h=F('.00001645')
assert h*h>4*F('1.6')*g*g
def budget(y):
 L=1/(1-y)
 return I0/(1-curv*y*y)+2*h*(2*L+L*L)
assert budget(0)>F('.019')
R=F('.35')
def mass(t):return F(15,8)*(t-2*t**3/3+t**5/5)
J=10/R**2
for i in range(100):
 J+=16000*(mass(F(i+1,100))-mass(F(i,100)))*budget(F('.64')+F('.4')*R*F(i+1,100))
U=F('.001995435')
print('risk lower billionths',int(10**9/J))
print('risk ratio floor thousandths',int(1000/(U*J)))
local=F('.03513')**2/(F('.060504')*(F(1,43000)+F(1,47000)))
print('local information lower thousandths',int(1000*local))
print('local rival upper thousandths',int(16000000*budget(F('.64')))+1)
print('local ratio floor thousandths',int(1000*local/(16000*budget(F('.64')))))
assert 1/J>F('.002065215') and U*J*F('1.034')<1
assert local>F('1.16')*16000*budget(F('.64'))
assert F('11.8')+2*F(22,7)*11800/36<2080
assert F(2080,1)/(2*F('3.14')*2)<166
assert 1-U*J>F('.0337')
D=23601+2
depth=(D-1).bit_length()+(D-2).bit_length()
pulse=F('.07')
assert depth==30 and 2*D-3==47203
assert F(22,7)/pulse<45 and (F(22,7)/pulse)**2<2020
print('routing layers, dimensionless duration',depth,depth*pulse)
