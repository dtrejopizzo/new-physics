from fractions import Fraction as F
from math import comb
n=892
for lim,c in [(0,99),(10,97),(30,94)]:
    p=(1-F(c,100)**2)/2
    risk=sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(lim+1))+F(1,4000000)
    print(lim,c,'upper false certification per billion',-(-risk*10**9//1))
    assert risk<F(1,1000)
