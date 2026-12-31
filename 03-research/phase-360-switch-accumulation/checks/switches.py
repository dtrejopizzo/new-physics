"""Uniform two-pole replacement error in the normalized drive model."""
from fractions import Fraction as F
D,S,a,b=map(F,('4','.16','.04','1/3'))
for m in [64,128,256,512]:
    h=D/m
    e2=(S/(3*a*b))**2*D*h**6/7
    # sqrt(e2) bounded from above by using sqrt(7)>2.645
    assert F('2.645')**2<7
    bound=F('.018')*F('.4')*S*2*h**3/(3*a*b*F('2.645'))
    assert bound**2>F('.018')**2*F('.4')**2*e2
    print('cells',m,'pieces',18*m,'uniform error upper trillionths',int(bound*10**12)+1)
    if m==64:
        assert F('.011617100')-bound>F('.01161')
