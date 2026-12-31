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
cross=[words[2],words[3]]
def moment(group):
    return sum(pair(w,e)+pair(w,e,cross)/100 for w in group)/len(group)
s=moment([w for w in words if w not in AB])
a=moment(AB)
lo=(t-e)**2*F(9702,10000)
hi=(t+e)**2
m=(lo+hi)/2
u=F(1,25)
f=F(1,500)
assert 2*F(5,100)**2/4+F(75,100000)==f
p=F(2,3)*F(9,10)*(1-f)
d=F(58,100)
assert 100000*(p-d)**2>32
assert 8/F(27,10)**32<F(1,10**12)
V=F(2,3)*s+F(1,3)*(f+u*u)*a
R=16*V/(100000*m*m*(d+u*(1-d))**2)+((hi-lo)/(2*m))**2+F(1,10**12)
L=1/(1+100000*t**4/(4*mass(2,0)))
print('split, aligned, weighted, risk upper, oracle floor, reduction floor in millionths')
print(*[-(-x*10**6//1) for x in (s,a,V,R)],int(L*10**6),int((1-R/L)*10**6))
assert R<L
