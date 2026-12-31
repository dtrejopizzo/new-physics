from fractions import Fraction as F
from math import ceil
for d in (96,112):
    for L in (F(1,10),F(2),F(30)):
        for S in (F(1,5),F(4),F(400)):
            for n in (2,7,50):
                step=min(L/n,S/(2*n*n))/d
                assert (1-F(1,n))*L+d*step<=L
                assert (1-F(1,n))*S+2*n*d*step<=S
                assert (2*L+S+2*S+4*L+2*L+8*L+L**2)<=20*L+4*S+L**2
for j in range(1001):
    u=F(j,1000)
    assert u*(3-2*u)**2+(1-u)*(1+2*u)**2==4-3*(2*u-1)**2
print('54 grid and 1001 gradient identities OK')
for e in (F(1),F(1,2),F(1,10)):
    L,S=F(1),F(2)
    C=20*L+4*S+L**2
    n=ceil(128*C/e**4)
    assert 2*C/n<=e**4/64
    print('survival floor',e,'sufficient cells',n,'local frame changes at most',97*n)
