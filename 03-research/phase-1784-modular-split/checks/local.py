from fractions import Fraction as F
for q in (F(1,4),F(1,2),F(3,4)):
    g0,g1=q,F(1)
    W=2*q/(1+q)
    D=q*(q-1)**2/(2*q*(1+q))
    assert D+W==(g0+g1)/2
    assert W-q==q*(1-q)/(1+q)
    slope=4*q*(1-q)/(1+q)**2
    assert slope**2<=4*(D+W)*D
    print(q,'mean premium, modular, record', (1-q)/2,D,W-q)
assert F(1,2)-F(1,4)==F(1,4)
