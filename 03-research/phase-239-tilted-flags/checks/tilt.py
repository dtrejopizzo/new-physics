from fractions import Fraction as F
for b in (F('.349'),F('.35')):
    K = 4*b**4
    m,p = F(1,4)-K,F(1,4)+K
    gap = 2*K*K-m**3
    ratio = gap/(p*m*m)
    tilt = 4*gap*ratio/(p*m**3*(1-ratio))
    assert 0 < ratio < 1
    print(b, 'd/e <', (ratio*1000000).__ceil__(), 'ppm, mean squared tilt <', (tilt*1000000).__ceil__(), 'ppm')
