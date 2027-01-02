from fractions import Fraction as F
from math import factorial
def tail(x):
 return 1/sum(x**j/factorial(j) for j in range(60))
v,k,a=F(1,64),F('.98'),F('.15')
m=k*a
kl=25000*v*m*m/(2*(1-m*m))
# exp(4.5)<99
assert (1-F(9,2000))**(-1000)<99 and kl<F('.98')*F('4.5')
t=1-F(1,10**9)
L=v+(F('.99')-v)*(1-t)+F('.01')*(1-t)**2
mu=80000*t*t*v/8
signal=k*F('.70')*v/L
assert signal>F('.685') and mu>156
cut=F('.32')
size=tail(100*cut**2/2)
miss=4*(tail((156-100)**2/F(312))+tail(100*(F('.685')-cut)**2/2))
print('KL upper milli',int(kl*1000)+1,'size and miss upper ppm',int(size*10**6)+1,int(miss*10**6)+1)
assert size<F('.01') and miss<F('.01')
d=v+(F('.99')-v)/2+F('.01')/4
u=k*F('.70')*v/d
blind=25000*d*u*u/(2*(1-u*u))
assert blind<F('.98')*F('4.5')
print('wider untagged KL upper milli',int(blind*1000)+1)
