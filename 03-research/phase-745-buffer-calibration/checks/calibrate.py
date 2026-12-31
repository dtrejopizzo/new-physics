from fractions import Fraction as F
n,r=86000,8000
assert not n%4 and not r%4
assert (n+r)*22+7*60*21<=100000*21
q=F('.0918')
assert F('.94')**2*(F('.10497')-F('.0005'))**2/F('.10497')>q
y0=F('.096')+F('.001')/F('.247')
assert y0<F('.101') and F('.09583')-F('.001')/F('.247')>F('.091')
m=(q*F('.414')+F(1,900))/2
b=q*F('.247')*F('.90')
ratio=F('.001')/(F('.247')*F('1.09583')-F('.001'))
lower=b*b/m/(F(1,n)+ratio**2/r)
print('information floor per gain, absolute',int(lower),int(lower*F('.9')))
assert lower>1830 and lower*F('.9')>1647
for radius,P,cap in [(F('1.101'),F('.460'),F('.009')),(F('.105'),F('.414'),F('.00075'))]:
    risk=(q*P+F('.001'))/2/(F('.9')*b)**2*(F(1,n)+(radius/F('1.091'))**2/r)
    print('radius, upper millionths',radius,1+int(risk*10**6))
    assert risk<cap
# Standalone one-sided pilot certificate, no transmission floor.
assert F('.94')**2*F('.10497161')<F('.093')
v=(F('.093')*F('.414')+F('.001'))/2
eps=F('.0041')
assert r*eps**2>6*(v+eps/3)
from math import factorial
assert sum(F(3**j,factorial(j)) for j in range(10))>20
cut=F('.0255')
floor=((cut-eps)/F('1.101'))**2/v/(F(1,n)+ratio**2/r)
print('pilot threshold, information floor',cut,int(floor))
assert floor>1644 and 2*r*cut==408
# Known reference on the same instantaneous comparator.
Q=F('.113')
alpha=F('.044')
assert alpha**2*(Q/(1-Q)+Q**2+Q**2/(1-Q))<F('.0003')
