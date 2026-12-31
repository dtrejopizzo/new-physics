from fractions import Fraction as Q
g=Q(1,48)
assert Q(4,3*4**8)<Q(1,256)
assert g-(g+2)/256>=g/2
assert 192>12500*(g/4/128)**2
for d in range(1,101):
    m=d*d
    assert Q(1,16*12*d*m)*2*2*d*m==g
print('slope',g,'floor',g/4,'dimensions 1..100, shot certificate vacuous')
