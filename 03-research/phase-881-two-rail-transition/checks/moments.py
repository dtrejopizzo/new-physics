from fractions import Fraction as F
from math import comb
for a in (F(51,100), F(3,5), F(7,10)):
    w=a*a-F(1,4)
    lo,hi=F(1,2)-a,F(1,2)+a
    p=F(1,2)-1/(4*a)
    for bit,q in enumerate([p,1-p]):
        assert lo*(1-q)+hi*q==bit
        assert (lo-bit)**2*(1-q)+(hi-bit)**2*q==w
    assert p*(1-p)==w/(1+4*w)
    assert w/(1+4*w)>w/4
    for n in range(1,9):
        var=sum(F(comb(n,k),2**n)*(k-F(n,2))**2 for k in range(n+1))
        assert var==F(n,4)
        b=1/(1+4*w)
        assert (1-b)**2*var/n+b*b*w==w/(1+4*w)
    print('variance',w,'unsmoothed score squared',p*(1-p))
