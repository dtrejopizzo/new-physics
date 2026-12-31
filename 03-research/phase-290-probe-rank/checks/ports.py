"""Gaussian integer amplitudes, t=1/2. Twice normalized Bell amplitudes
in squared norm; unnormalized spinors have squared norm two."""
axes = [((1,1),(1,-1)), ((1,1j),(1,-1j)), ((1+1j,0),(0,1+1j))]
total=0
for axis,sign in zip(axes,(1,-1,1)):
    part=0
    for a,u in zip((1,-1),axis):
        for b,v in zip((1,-1),axis):
            # Both source-side particles exit through the discarded ports.
            amp=u[0]*v[1].conjugate()-u[1]*v[0].conjugate()
            norm=(amp*amp.conjugate()).real
            assert norm in (0,4)
            part-=a*b*sign*int(norm)
    assert part==8
    total+=part
# denominator 2 Bell, 2 each spinor, 4 splitter, 6 input settings
from fractions import Fraction as Q
signal=Q(total,2*2*2*4*6)
null=signal/2
gap=(signal-null)/2
exponent=100000*gap**2/2
assert signal==Q(1,8) and exponent>48
print('ideal',signal,'Gaussian ceiling',null,'midpoint',signal-gap,'tail exponent',exponent)
