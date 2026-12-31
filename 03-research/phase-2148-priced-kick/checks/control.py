from fractions import Fraction as F
from math import isqrt
tau=F(1,25)
err=tau**4*(F(10395,16)+F(5*945,12)+F(25*105,36))
for e,a,w,two,full in [(90,157565085,12950,70583797082,71632378470),(100,181738249,14147,97345935333,99048581760)]:
    tmax=F(w*1000,4*(a-1))
    assert tmax<F(1,40)
    # Conservative sum of absolute ridge weights
    s=F(1,3)+F(25,24)
    loss=64*s*s*err/90
    ratio=(1-loss)*two/full
    assert ratio>F(97,100)
    root=F(isqrt(a*w*1000)+1,10**9)
    cost=root/60*2*s*((12/tau**2)**2+120/tau**2)
    print(e,'fraction lower ppm',int(ratio*10**6),'Fourier budget upper',int(cost)+1)
n=99600
layers=3*2*2*48
gates=53*n+layers*(2*29*n+1)+2
print('layers',layers,'controlled passes',2*layers,'rails',7*n+2,'gates',gates)
