from fractions import Fraction as F
a,b,d=F(3648,100000),F(3848,100000),F(1,100000)
z=d*(d+b-a)/(a*b)
lo,hi=F(357,10**8),F(359,10**8)
assert 4*lo*(1-lo)<z<4*hi*(1-hi)
assert F(1431,10**8)<z<z/(1-z)<F(1432,10**8)
assert a>d
print("Z",z,"photon threshold bracket",lo,hi)
