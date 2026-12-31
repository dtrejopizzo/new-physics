from fractions import Fraction as F
from math import comb
N=100000
H=F(1,25)
C=F(572,1250)
# isotropic charge-three bath, two input electrons
assert F(2,5)**2*(F(1,2)+F(3,4))==F(1,5)
# check worst total charge-two probability by bath charge
def coeff(ps):
    a=[F(1)]
    for p in ps:
        a=[x*(1-p)+y*p for x,y in zip(a+[0],[0]+a)]
    return a[2]
from itertools import combinations
def prob(k):
    return sum(coeff([F(2,5)*((j<2)+(j in J)) for j in range(4)]) for J in combinations(range(4),k))/comb(4,k)
assert max(prob(k) for k in range(5))==C
mid=F(99,100)
U=(C/(N*H**2)+F(1,100)**2)/mid**2
I=F(1,50)**2*(2/F(1,5)+2/F(3,10))
L=4/(N*I+20/F(7,10)**2)
print('charge laws',*(prob(k) for k in range(5)))
print('upper, lower, guaranteed ratio',U,L,L/U)
assert U<F(303,100000) and L>F(565,100000) and L/U>F(187,100)
assert F(286,N)<F(535,10000)**2
drift=(F(535,10000)+F(1,100))**2/mid**2
assert drift<F(413,100000) and drift<L
for n in range(16):
    bits=[(n>>i)&1 for i in range(4)]
    flag=int(sum(bits)==2)
    assert flag*(-1)**sum(bits[2:])==flag*(2*int(bits[:2] in ([0,0],[1,1]))-1)
print('drift upper',drift,'flag identities 16')
