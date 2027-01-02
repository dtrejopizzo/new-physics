from fractions import Fraction as F
from itertools import product
b,h,t,e=map(F,(".1",".012",".912",".0000605"))
c=2*(1-2*F(".1")**2)**2-1
assert c==F(".9208")
A=t*t/2-e
S=t*t*F(".4")*c/2+e
def B(s,a):
    return b*b*s*s/(2*a*(1-(b*s/a)**2))
L=2*h*B(S,A)+h*h*(B(e,e)+B(e,1-t*t-e))+B(2*h*e,F(".9"))
def g(x):
    return x/(2+7*x/32)
lower=b*b*(1-g(50000*L)**2)
assert lower>F(".009732")>F(".009716")>F(400000,41172889)
for a,d,f in product(range(-3,4),repeat=3):
    norm=a*a+2*d*d+2*f*f
    if norm:
        M=F(2*(a*d+d*f),norm)
        assert M*M<=g(F(8*(d*d+4*f*f),norm))
print("record lower",lower)
