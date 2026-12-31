from fractions import Fraction as F
# MPR2 upper bracket c and lower pi
t=F(86746,10000)/(8*F('3.14159'))
assert t<F('.346')
assert t*(1-t)/16 < F('.119')**2
q=F('.092')
b=F('.119')
info=4*b*q*q/(2-q)**2
risk=1/(10+100000*F(55,32)*info)
print('G power upper, central FI upper, risk lower',t,info,risk)
assert info<F('.00111') and risk>F('.0049')
# Relaxed equality example at zero
j=F(1,8)
p=q/2
cells=[q*q*j,p-q*q*j,p-q*q*j,1-2*p+q*q*j]
full=sum((q*q*j)**2/c for c in cells)
print('relaxed full FI, coincidence FI',full,q*q*j/(1-q*q*j))
assert full>F('.0011')
