from fractions import Fraction as F
b,c=F('-.0814'),F('.46')
r,R=F('.7059'),F('.705904')
T=1+2*b*b+c*c
A=c+b*b
B=b*(1+c)
assert r*r<F('.498298')*(1-2*F('1e-10'))**2 and R*R>F('.498298')
lin=T+2*r*B
quad=T/2+r*r*A+2*R*B
derivative=lin-2*F('.955')*quad
k=F(44,7)/1472
rem=128*F('2.92')**4*k**2/24
print('negative slope lower thousandths',int(-derivative*1000),'remainder upper thousandths',int(rem*1000)+1)
assert derivative+rem<F('-.2')
