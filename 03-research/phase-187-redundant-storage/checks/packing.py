from math import comb
from fractions import Fraction as F
for n,t in [(100,1),(1000,10),(10000,100)]:
    V=sum(comb(n,j)*3**j for j in range(t+1))
    r=(V-1).bit_length()+20
    k=n-1-r
    assert k>0 and V*2**20<=2**r
    err=F(n,10000*(t+1))+F(1,2**20)
    print(n,t,k,'error upper millionths',-(-err*10**6//1))
