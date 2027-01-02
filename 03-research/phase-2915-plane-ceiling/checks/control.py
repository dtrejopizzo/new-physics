from fractions import Fraction as F
s=F('.77')
assert 27*s*s>16
p=F('.04')
for eta in (F(4,5),F(1)):
 b=s/4
 gap=1/(2*eta)-s/2-p/4
 assert gap>0
 upper=b+2*b*b/(gap+b)+p*b*b/(1-eta*p)
 print('efficiency',eta,'upper as fraction of eta squared times p, scaled up by 10000',int(upper*10000)+1)
 assert upper<(F('.38') if eta<1 else F('.45'))
