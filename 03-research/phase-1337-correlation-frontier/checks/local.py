from fractions import Fraction as F
v=14
c=F(1)
d=F(1,4)
upper=((v+F(1,2)+d)**2+(c+d)**2)/92000+((1+d)**2+d**2)/8000
lower=1/(F(100000,2*(v-c)**2)+10)
assert upper*5 < lower*4
print('joint upper', upper, 'single lower', lower, 'risk factor exceeds',lower/upper)
