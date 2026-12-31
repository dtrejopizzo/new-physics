from fractions import Fraction as F
from itertools import combinations,product
from functools import lru_cache
from math import prod
words=list(map(frozenset,combinations(range(4),2)))
AB=words[0],words[-1]
P=[F(0)]*256
for w,j,a in product(words[1:-1],words,AB):
    p=[F(1,10)*(i in j)+F(89,100)*(i in w) for i in range(4)]
    for bits in product((0,1),repeat=4):
        mass=prod(p[i] if bits[i] else 1-p[i] for i in range(4))/(32 if j in AB else 64)
        opts=[((0,),(1,2),(3,))[bits[i]+(i in a)] for i in range(4)]
        for y in product(*opts):
            P[sum(v<<(2*i) for i,v in enumerate(y))]+=mass/prod(map(len,opts))
D=[F(prod(((x>>(2*i))&1)-((x>>(2*i+1))&1) for i in range(4)),16) for x in range(256)]
assert sum(P)==1 and sum(D)==0 and min(P)>=0
def size(x):return bin(x).count('1')
def coeff(x,k):
    return sum((P[y] for y in range(256) if x&y==x and size(y)-size(x)==k),F(0))
A=[[coeff(x,k) for k in range(7)] for x in range(256)]
def kind(x):
    if P[x]:return D[x]/P[x]
    if A[x][1]:return 'rare'
    return None
@lru_cache(None)
def solve(mask,x):
    words=[y for y in range(256) if y&mask==x]
    p=sum(P[y] for y in words)
    if len({kind(y) for y in words}-{None})<=1:return F(0),0
    return min((p+solve(mask|i,x)[0]+solve(mask|i,x|i)[0],i) for i in (1<<j for j in range(8)) if not mask&i)
def leaves(mask=0,x=0):
    i=solve(mask,x)[1]
    if not i:return [[y for y in range(256) if y&mask==x]]
    return leaves(mask|i,x)+leaves(mask|i,x|i)
print(solve(0,0),len(leaves()))
print('rare',sum(A[x][1] for x in range(256) if kind(x)=='rare'))
print('higher',sum(1 for x in range(256) if A[x][2] and kind(x)==None))
print('nonsingleton valid',sum(any(D[x] for x in group) and len(group)>1 for group in leaves()))
N=100000
def bounds(e):
    reg=rare=F(0)
    for g in leaves():
        if len(g)==1:continue
        for x in g:
            row=A[x]
            if P[x]:
                assert not D[x]
                E=size(x)*P[x]+sum(row[k]*e**(k-1) for k in range(1,7))
                reg+=E*E/P[x]
            else:
                E=size(x)*row[1]+sum(row[k]*e**(k-2) for k in range(2,7))
                rare+=E
    return reg,rare
e=F(1,N)
reg,rare=bounds(e)
def upper(x):return -(-x*10**6//1)
assert reg<74 and rare<6
assert N*e**2*reg/(2*(1-e)**6)<F(193,10000)**2
print('regular and rare constants, upper millionths',upper(reg),upper(rare))
cost=solve(0,0)[0]
print('endpoint and finite upper millionths',upper(cost),upper(cost+48*e))
assert all(len(g)==1 for g in leaves() if any(D[x] for x in g))
def simple(x):
    for i in range(4):
        if ((x>>(2*i))&3) in (0,3):break
    return i,x%(4**(i+1))
seen={simple(x) for x in range(256) if P[x]}
print('simple visible rate',sum(A[x][1] for x in range(256) if simple(x) not in seen))
assert cost==F(62779847,12800000)
assert all(not A[x][1] or simple(x) in seen for x in range(256))
assert all(any(A[x][:3]) or not any(A[x]) for x in range(256))
assert all(not (any(P[x] for x in g) and any(not P[x] and A[x][1] for x in g)) for g in leaves())
