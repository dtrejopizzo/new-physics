from fractions import Fraction as F
# P=(I-(X+Z)/sqrt(2))/2. real(r) = -|r|^2
for j in range(1,501):
    u=F(j,100)
    real=-1/(1+u*u)
    imag=-u/(1+u*u)
    R=real**2+imag**2
    assert real==-R and (1+2*real)**2+4*imag**2==1
    # X coherence in outgoing even wave, computed as (1-Re s)/2
    assert (1-(1+2*real))/2==R
assert F(144,144+8)==F(18,19)
assert F(14,3)+24*F(2,10**12)<5
assert F(18,19*32)-F(2*6,16*1000)>F(1,36)
assert 2*2*16/(6*2)<9
print('500 unitary scattering checks; visibility > 1/36 at T=10^6; excess energy < 5')
