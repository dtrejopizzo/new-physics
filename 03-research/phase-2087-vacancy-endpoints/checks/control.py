from fractions import Fraction as F
# Uniform jump distortion for the large endpoint bank.
# -log(.8)/2 = sum .2^j/(2j), bound the tail geometrically.
x=F(1,5)
assert sum(x**j/(2*j) for j in range(1,6))+x**6/(12*(1-x))<F(12,100)
# Flags, singleton transfers, optional wait and balanced pulse.
assert 1-F(7,2)*F(1,25)==F(86,100)
for m in (128,192,256,512,1024):
    p=F(27,25)**m/2**(m//5)
    e=F(1,25*m)+10*p
    cost=(5*e+4*p)/(1-2*p)
    for H in (0,100):
        lower=(1-(H+1)*p)*(1-cost)**H*F(88,100)**2*F(86,100)
        assert lower>0
        print(m,H,(H+1)*m+1,int(lower*10**6))
        if m==256 and H==100:assert lower>F(61,100)
