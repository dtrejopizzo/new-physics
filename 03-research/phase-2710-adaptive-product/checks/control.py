from fractions import Fraction as F
from math import comb
for j in range(1,11):
    k=2*j
    f=F(k*comb(k,j),2**k)
    assert f*f>=F(".62")*(k-1)
assert f*f>F(".62")*k
mu=25000*F(".912")**2*F(".012")
assert 23**2>2*mu
low=F("1.24")*(mu-5)-F("1.62")*23
assert low>mu
print("adaptive to fixed leading gain ratio at least",(3*mu+low)/(4*mu))
