from fractions import Fraction as F
from collections import defaultdict
# Average cos(k theta) at roots of z^L=-1 via Laurent monomials.
for n in range(2,18):
    L=n+1
    M=9*L+3
    mean=lambda j:0 if j%L else (-1)**(abs(j)//L)
    exact=defaultdict(int)
    for j in range(-M+1,M):
        exact[abs(j),1]+=2*mean(j)
        exact[abs(j),0]-=mean(j-1)+mean(j+1)
    expect=defaultdict(int,{(0,1):2,(1,0):-2})
    for k in range(1,M+1):
        for shift,degree,factor in [(0,1,4),(-1,0,-2),(1,0,-2)]:
            j=k*L+shift
            if j<M:
                expect[j,degree]+=factor*(-1)**k
    assert all(exact[t]==expect[t] for t in set(exact)|set(expect))
print('lag coefficient tables',16)
# All times in units g. Angular units pi.
R,w,rate=5,F(1,4),F(1,3)
assert rate*(R-w)>=F(4,3)
assert rate*w<1 and R-1>w
n=6250
T=F(2,5)
risk=64/(n*T**2*F(1,4))
assert 16*n==100000 and 1-risk/4==F(117,125)
print('elapsed periods, electrons, score floor',2*n,16*n,1-risk/4)
