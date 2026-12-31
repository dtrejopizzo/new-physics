from fractions import Fraction as F
from itertools import combinations
from math import prod
words=list(map(frozenset,combinations(range(4),2)))
AB=(words[0],words[-1])
t,b=F(1,10),F(89,100)
e=F(1,1000)
def pair(w,r,targets=AB):
    def term(j,a):
        p=[t*(i in j)+b*(i in w) for i in range(4)]
        return prod((p[i] if i in a else 1-p[i])+r*((i in j)+(i in w)) for i in range(4))
    return sum((F(1,4) if j in AB else F(1,8))*term(j,a) for j in words for a in targets)
s=sum(pair(w,0) for w in words)/6
w=words[1]
cross=[j for j in words if j not in AB and j!=w and w&j]
assert len(cross)==2
S=pair(w,e)
C=pair(w,e,cross)
v=F(98,100)*F(99,100)
lo=(t-e)**2*v
hi=(t+e)**2
m=(lo+hi)/2
risk=(16*(S+C/100)/19000+((hi-lo)/2)**2)/m**2+F(1,10**9)
L=lambda n:1/(1+n*t**4/(4*s))
print(S,C,risk,L(37500),L(100000))
v0=(1+v)/2
sigma=F(35,10000)
assert sigma**2>(t+e+(t+e)**2/2)/9000
R=16*(S+C/100)/19000/((t-e)**4*v0**2)+(((1-v)/2+2*(t+e)*sigma/(t-e)**2)/v0)**2+F(1,10**9)
print('pilot risk upper millionths',-(-R*10**6//1))
assert F(1,4)*F(9,10)**2==F(2025,10000)
assert F(1,8)*F(9,10)**2==F(10125,100000)
assert 2*F(3,8)**25<F(1,10**9)
assert R<F(81308,10**6)<L(100000) and L(37500)>F(225247,10**6)
assert risk<F(71782,10**6)
assert F(81308,10**6)<F(37,100)*L(37500)
