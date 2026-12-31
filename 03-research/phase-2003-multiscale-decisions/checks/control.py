from fractions import Fraction as Q
from itertools import permutations
from math import factorial
n=8
def value(order,d):
    return sum(max(sum(i%2==a for i in order[j:j+d]) for a in (0,1)) for j in range(0,n,d))
totals=[0]*3
for order in permutations(range(n)):
    row=[value(order,d) for d in (2,4,8)]
    assert row[0]>=row[1]>=row[2]
    for i,x in enumerate(row):
        totals[i]+=x
v=[Q(x,n*factorial(n)) for x in totals]
assert v==[Q(5,7),Q(22,35),Q(1,2)]
print('partition means',*v,'average loss', (v[0]-v[2])/2)
for L in (2,10,100):
    q=L+20
    n=q**(8*(L+1))
    assert (q**(L+1))**8==n and L*L<=n
    assert (L*n**6)**2<=n**13 and 19*q<=q*q
    assert 2*n**5>3*L*n**4+2*L
    assert Q(2,L)+Q(1,n)<=Q(3,L)
    print('L',L,'q',q,'error',Q(q-1,q),'gap cap',Q(3,L))
for L in (2,4,7):
    shifted=[0]*L
    for j in range(L):
        shifted[(j+1)%L]+=int(j<L-1)
    assert sum(shifted)==L-1
