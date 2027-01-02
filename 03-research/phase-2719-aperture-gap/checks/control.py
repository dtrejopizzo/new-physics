from fractions import Fraction as F
for i in range(1,100):
    t=F(i,100)
    for lo,hi in [(t/3,(2+t)/3),(t/2,(1+t)/2)]:
        q=(t-lo)/(hi-lo)
        assert 0<q<1 and q*hi+(1-q)*lo==t
    b=t/100
    w=2*b*(1-b)
    r=w/(w+(1-b)*t*(1-2*b))
    assert r==2/(102-2*t) and r<F(1,50)
    assert 1-r>0 and (1-r)**2>4*r
print('99 compression and strict oracle comparisons OK')
