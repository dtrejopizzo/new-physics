from fractions import Fraction as F
for s in (F(1,10),F(1,2),F(9,10),1-F(1,10**16)):
    e=1-s
    a=1-e-s*s
    b=1-e
    assert a==e*s and b==s and a*b==s*s*e
    assert F(1,2)-e/(1+e)==s/(2*(2-s))
    print('amplitude and protected margin',s,s/(2*(2-s)))
# -log(1-s) <= s/(1-s), upper bound on K^2 minus U^2.
s=F(1,10)
upper=2*s/(1-s)-2*(2*s-s*s)
assert upper<0
print('hot sideband difference upper',upper)
