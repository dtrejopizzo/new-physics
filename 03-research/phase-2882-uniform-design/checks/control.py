from fractions import Fraction as F
s,a=F('.05'),F('.8')
k=max(s/(2*a*(1-a)+(1-2*a)*s),s*(1-s)/((a+s)*(1-a-s)))
c=1-(1-k)/4
R=(1-c)/(1+c)
assert R>0 and c*(1+R)==1-R
root=F('.017321')
assert root**2>F(3,10000)
ratio=F('.7')/(1+2*(root/F('.053584')+F('.001')))**2
assert ratio>F(1,4)
print('fixed radius',R,'adaptive lower bound',ratio)
