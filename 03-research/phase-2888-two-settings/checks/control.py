from math import factorial
from fractions import Fraction as F
x,z,a,U,V,m,e=map(F,['.016','.179','.79','.005','.19','.795','1e-9'])
r2=U*V/(1+m)**2
assert x+z==F('.195') and x*z>r2
vac=[1-a-U-(1-m)*(1-x),(1-a)*(1-V)-(1-m)*(1-z)]
assert min(vac)>F('.001')+3*e
h=(a+U-m*(1-x))/2
j=(a+V-2*a*V-m*(1-z))/2
assert min(h,j)>3*e
assert (h-3*e)*(j-3*e)>r2/4
print('vacuum ppm floors',*[int((v-3*e)*10**6) for v in vac])
print('single determinant lower trillionths',int(((h-3*e)*(j-3*e)-r2/4)*10**12))
delta=F(300,54*2400**3)
assert delta/(1-delta)<e
for cost,gap,inv,peak,slew,action in [(F('.195'),F('.75'),F('1.16'),2,42,1),(F('.795'),F('.006'),13,33,19000,11)]:
 amp2=cost/F('.8')/(1-delta)**2*6
 assert cost/(1-delta)<F('.8')*(1-gap)
 assert inv**2*gap>=1 and inv**2*amp2<peak**2
 assert peak*(6*F(22,7)+F(1,400))+F(peak**3,2)<slew
 assert sum(F(action,2)**i/factorial(i) for i in range(30))>1/gap
 print('gap peak slew action',gap,peak,slew,action)
 freq=6*F(22,7)
 accel=peak*(freq**2+freq/200+F(1,60000))+peak**3*(freq+F(1,400))/2+F(3,2)*peak**2*slew
 print('pole inverse ceilings',int(peak+F(slew,96))+1,int(slew+accel/96)+1)
