from fractions import Fraction as F
c=F(16,25)
x=F(43,100)
leak=F(24**2*10,400**2)+F(1,2500)
r2=F(171,1000)**2
assert leak<F(7,100)-r2
assert F(4,5)*(9+F(4,200))/(1-F(16,1000))+F(6,5)*(4+F(24*22,7*200))<13
G=8*c*c*(1-c)*x/9
L=c*c/3
p=F(1,4)-c*c/12
s=F(51,1000)
assert F(1,20)/F(995,1000)<s
a=G/2
b=F(1733,1000)*a
e=G*s
assert (a+b+2*e)<L
assert (a+e)/(2*L)<p and (b+e)/(2*L)<F(1,2)-p
H=2*(a*a+e*e)/(p-(a+e)/10)+2*(b*b+e*e)/(F(1,2)-p-(b+e)/10)
B=4/(100000*H+2400)
U=(1/(92000*L**2)+F(1,100)*(1/(8000*L**2)+F(1,10000)))/F(99,100)**2
assert F(1733,1000)**2>3
assert H<F(2471,100000)
assert U<F(665,10**6) and B>F(821,10**6)
assert U/B<F(81,100)
print('balanced compression and simulation probabilities OK')
print('passive upper',U,'fixed interacting lower',B,'ratio below 0.81')
