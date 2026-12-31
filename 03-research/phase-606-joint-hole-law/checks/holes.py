from fractions import Fraction as F
half=F(1,2)
for q in [F(0),F(1,10**6),F(1,4),half]:
    flags={(1,1):q,(0,0):q,(1,0):half-q,(0,1):half-q}
    def avg(fn):
        return sum(p*fn(x,y) for (x,y),p in flags.items())
    # Equal block weights, unit readout along the plus combination.
    for s in (-1,1):
        raw=avg(lambda x,y: ((x+y)*(2-x-y)+(x+s*y)**2)*F(1,4))
        assert raw==half-q/2+s*q/2
    # Diagonal aperture compressions and no exterior holes.
    off=avg(lambda x,y: (2*x+y)*(x+3*y)*F(1,100))
    assert off==(5*half+7*q)/100
    print(q,'contrast',q,'off',off,'risk floor',max(0,1-100000*q)*half)
