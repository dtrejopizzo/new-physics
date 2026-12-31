from fractions import Fraction as F
from itertools import product
cases=0
for r in [F(i,10) for i in range(-9,10)]:
    for s,c in [(0,1),(F(3,5),F(4,5)),(1,0)]:
        q=both=diff=pop=0
        for x in product((0,1),repeat=6):
            p=F(1,2)
            for a,b in zip(x,x[1:]):
                p*=(1+r*(2*a-1)*(2*b-1))/2
            def hole(i):
                return (1-x[i])*(1-c*c*x[i+1]-s*s*x[i+2])
            q+=p*hole(0)
            both+=p*hole(0)*hole(3)
            diff+=2*p*(1-x[0])*(x[1]-x[2])
            pop+=p*(c*c*x[1]+s*s*x[2])
        assert pop==F(1,2) and diff==(r*r-r)/2
        assert q==(1+r*c*c+r*r*s*s)/4
        if s==0:
            assert both==q*q*(1+r*r)
        cases+=1
print(cases,'two-triple laws including 19 adjacent-pair flag correlations')
