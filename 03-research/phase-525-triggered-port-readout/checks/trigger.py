from fractions import Fraction as F
Q = 509
pi = F(22,7)
D = 2000000
arm = 254*8*pi
assert D-arm > 0 and D+arm < 2006387
assert 2**23 < 8*D <= 2**24
assert F(1,12)-1/(2*pi*pi) < F(1,30)
routing = pi*pi/(3*32**2*30)
assert (8*pi)**2*(Q**2-1)/12+1 < 80*65152*3
tail = ((65152*pi+40)/D)**2
# relative timestamp quantization +/- 1/8, actuator phase error <= 1/128
phase = F(1,32)+F(1,128)+pi/4096
assert pi/512 < F(1,128)
lossy = F(446005,10**6)-F(16,25)*(routing+tail+phase)
gap = lossy-F(227108,10**6)
assert gap > F(18,100)
for name,x in [('routing',routing),('tail',tail),('phase',phase),('success',lossy),('gap',gap)]:
    print(name,int(x*10**6),'ppm floored')
