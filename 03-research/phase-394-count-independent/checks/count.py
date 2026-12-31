from fractions import Fraction as F
from math import comb
N=1414
d=11
m=3
A=F('.008')
s=F('1e-8')
q=F('0.00005')
z=4*(A/2)**m+(m*m+m)*s
G=N*16*d
bad=8*comb(d,6)*(N*F('1e-5'))**6
tr=1+F('.46')**2+2*F('.0814')**2
assert 2*tr/(1-tr/52)<F('2.52')
noise=N*F('2.52')*q/(1-2*q)**2/1300**2
risk=F('.000656585')+noise+F('.49')*(bad+4*G*z*z)
print('slots per copy',32*d*4*m,'total',G*8*m,'risk ceiling trillionths',-(-risk*10**12//1))
assert risk<F('.000657')
q0=F('0.00003')
v=F(1,4000)
assert F('.95')**2*(1-F('.9')*F('.955'))/(4000*F('.9')*F('.955')**3)<v
extra=4*q0*F('.35')**2*(F('.0053')+q0*(1+v))
raw=risk-noise+N*F('2.52')*q0/1300**2+extra
print('unknown risk ceiling trillionths',-(-raw*10**12//1))
assert raw<F('.000657')
