from fractions import Fraction as F
a,b,d=F(4,5),F(1,5),F(9,10)
assert a+b==1 and 4*a*b==F(4,5)**2
for l,r in ((F(1),F(1)),((1+d)/2,(1-d)/2),((1-d)/2,(1+d)/2)):
    h,k=(l+r)/2,(l-r)/2
    det=a*b*(h*h-k*k)
    assert det>0
    tr=(b*h*((a*k)**2+a*b*h*h)+a*h*((b*k)**2+a*b*h*h)-2*a*b*k*k*h)/det
    assert tr==h
contrast=F(4,5)
assert d>contrast and d**2>contrast
print('endpoint distance loss at least',2*(d-contrast))
print('two-mode integrated deficit lower',(d*d-contrast)/2)
print('mean squared recovery error lower',(d-contrast)**2/2)
