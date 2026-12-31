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
from math import comb
def subsets(w,k):
    return [frozenset(v) for v in combinations(w,k)]
def mass(k,r):
    return sum(pair(w,r) for w in subsets(range(4),k))/comb(4,k)
def pattern(k,r):
    w=frozenset([0,2,1,3][:k])
    cross=[j for j in words if j not in AB and len(j&words[1])==1]
    return pair(w,r),pair(w,r,cross)
cross=[j for j in words if j not in AB and len(j&words[1])==1]
split=[j for j in words if j not in AB]
def bound(i):
    return sum(pair(w,e)+pair(w,e,cross)/100 for a in split for w in subsets(a,i))/(4*comb(2,i))
M=[bound(i) for i in range(3)]
q=F(10,11)
S=M[2]+2*q*(1-q)*max(0,M[1]-M[2])+(1-q)**2*max(0,M[0]-M[2])
lo=(t-e)**2*F(9702,10000)
hi=(t+e)**2
m=(lo+hi)/2
assert 4*F(9,20)**2*F(11,20)**2>F(244,1000)
assert 2*50000*F(14,1000)**2>19 and 2/F(27,10)**19<F(2,10**8)
R=16*S/(23000*m*m)+((hi-lo)/(2*m))**2+F(2,10**8)
L=1/(1+37500*t**4/(4*q*q*mass(2,0)))
print('mass upper, risk upper, oracle floor, reduction floor (millionths)',-(-S*10**6//1),-(-R*10**6//1),int(L*10**6),int((1-R/L)*10**6))
assert R<L
