from fractions import Fraction as F
c,d=F(3,5),F(4,5)
S=2+d
assert 1-c*c==d*d and d>c*c
threshold=S*d
print('critical squared half-width',threshold)
for A2 in [F(1),threshold,F(4),F(16)]:
    g=max(F(0),(A2*d-S*d*d)/(A2*(S+d)))
    shrink=A2*g/(d*d+A2*g)
    base=S*S+A2
    hi=S*S/(1-g)+A2*d*d/(d*d+A2*g)
    if g:
        assert S/(1-g)==A2*d/(d*d+A2*g)
        assert hi<base
        assert A2*(1-shrink)**2+d*d*shrink**2/g==A2*d*d/(d*d+A2*g)
    else:
        assert hi==base and A2<=threshold
    print('A squared',A2,'radial fraction',g,'shrinkage',shrink,'scaled upper',hi/(4*c*c))
