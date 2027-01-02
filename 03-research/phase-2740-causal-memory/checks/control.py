from fractions import Fraction as F
r=F(1,10**14)
overlap=(1-r)*(1-r/2)**2
assert 2*(1-overlap)<F(1,10**12)
D=F(14,10**6)
d=2*D/(F(1,4)-D)
ratio=(F(88209,493184)-6*d)/(F(1,16)+6*d)
assert ratio>F(28,10)
print('squared error bound',2*(1-overlap),'ratio bound',ratio)
