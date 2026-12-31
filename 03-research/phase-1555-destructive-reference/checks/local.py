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
v=F(98,100)*F(99,100)
v0=(1+v)/2
sigma=F(35,10000)
assert sigma**2>(t+e+(t+e)**2/2)/9000
q=F(10,11)
M=[sum(pattern(k,e)[i]*w for i,w in enumerate([1,F(1,100)])) for k in range(3)]
# conditional average for one occupied rail uses symmetric targets
S=M[2]+2*q*(1-q)*max(0,M[1]-M[2])+(1-q)**2*max(0,M[0]-M[2])
R=16*S/26000/((t-e)**4*v0**2)+(((1-v)/2+2*(t+e)*sigma/(t-e)**2)/v0)**2+F(1,10**9)
L=1/(1+37500*t**4/(4*q*q*mass(2,0)))
def down(x):return int(x*10**6)
def up(x):return -(-x*10**6//1)
print('millionths triggered mass upper, risk upper and oracle lower',up(S),up(R),down(L))
def avg(k,p,values):
    return sum(comb(4-k,i)*p**i*(1-p)**(4-k-i)*values[i] for i in range(5-k))
cross=[j for j in words if j not in AB and len(j&words[1])==1]
means=[mass(i,e)+sum(pair(w,e,cross) for w in subsets(range(4),i))/(100*comb(4,i)) for i in range(5)]
nom=[mass(i,0) for i in range(5)]
def lower(lo,hi):
    p=1/(2-lo)
    r=1/(2-hi)
    A=B=0
    for k in range(5):
        bot=comb(4,k)*(lo/2)**k*(1-hi/2)**(4-k)
        top=comb(4,k)*(hi/2)**k*(1-lo/2)**(4-k)
        common=sum(comb(4-k,i)*p**i*(1-r)**(4-k-i)*nom[i] for i in range(5-k))
        vals=M if k==2 else means
        best=sum(comb(4-k,i)*r**i*(1-p)**(4-k-i)*vals[i] for i in range(5-k))
        A+=top/common
        B+=bot/best
    return v*v*B/(2*A)
for start,end in ((9000,9900),(9900,10000)):
    l=min(lower(F(i,10000),F(i+1,10000)) for i in range(start,end))
    print('efficiency endpoints in 1e-4, FI trace ratio lower millionths',start,end,down(l))
    assert l>1
assert 6*F(9,20)**2*F(11,20)**2>F(367,1000)
assert F(1,2**57)<F(1,10**9)
assert R<F(102870,10**6) and L>F(193728,10**6)
assert R<F(54,100)*L
