from fractions import Fraction as F
K,B=700000,20
pi=F(22,7)
eps=8*(2*pi*B+2*pi*pi)/K
L=4*(F(3,2)*B+3)/K
delta=16*eps+32*L**2
rho=(2+F(1415,1000))*delta
assert F(1415,1000)**2>2 and 6*pi<B
assert delta<F('.0267') and rho<F('.092')
assert 8*(1-F('.08')**2/2)**4>F('2.80')**2
assert F('2.80')-F('.10')-2*delta>F('2.6')
assert (F(384,16000)+rho**2)/F('2.25')+F('.000001')<F('.0152')
print('score error upper',delta,'mismatch upper',rho)
print('energy per electron upper',(F(K+B)**2)/(2*K))
