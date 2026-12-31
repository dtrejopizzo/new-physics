from fractions import Fraction as F
from math import comb
def pos(b,n):
    if min(b)>0:return 1
    assert n>0
    left=[b[0]]
    right=[b[-1]]
    while len(b)>1:
        b=[(x+y)/2 for x,y in zip(b,b[1:])]
        left.append(b[0])
        right.append(b[-1])
    return pos(left,n-1)+pos(right[::-1],n-1)
p=[F(41,100*i) for i in range(1,25)]
p[1]-=1
m=len(p)-1
leaves=pos([sum(p[i]*F(comb(j,i),comb(m,i)) for i in range(j+1)) for j in range(m+1)],16)
assert sum(F(9,10)**i/i for i in range(1,60))>F('2.29')
k=F('.41')*(3+F(9,11))/4
assert F('.81')/F('2.29')<k
M=[2934,3005,3081,3165,3256,3357,3468,3593,3734,3894,4079]
gaps=[]
for j,u in enumerate(M):
    t2=F('.35')**2*j/10
    gaps.append(u-985*64*t2*k/(1-16*t2**2))
assert min(gaps)>90
print('Bernstein leaves',leaves,'price factor',k,'minimum nodal slack',min(gaps))
