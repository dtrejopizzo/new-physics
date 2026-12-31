from fractions import Fraction as F
a,b,eta=F('.03'),F('.45095'),F('.95')
c=4*b*b
assert F('.45')**2 < b*b*(1-4*a*a) < b*b < F('.451')**2
margin=eta**2/4-b*b-eta*(1-c)*a/2
info=10/a**2+100000/(F(1,4)-a*a)
assert margin>0 and info<416666 and 1/info>F(24,10**7)
print('margin',margin,'risk lower',1/info)
