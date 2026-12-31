from fractions import Fraction as Q
from itertools import product
rows=((Q(4,5),Q(1,5)),(Q(1,5),Q(4,5)))
f=[[prior*x for x in row] for row,prior in zip(rows,(Q(3,5),Q(2,5)))]
assert all(row[1]/4<=Q(1,5) for row in rows)
assert f[0][0]+f[1][1]-Q(1,4)*(f[1][1]-f[0][1])==Q(3,4)
n=0
for i,j,k in product(range(1,6),range(1,6),range(6)):
    c=(Q(i,5),Q(j,5))
    e=Q(k,5)
    v=sum(c[x]*f[x][x] for x in range(2))
    miss=[sum((1-(1-e)*c[x])*a[x] for x in range(2)) for a in f]
    q=miss.index(max(miss))
    r=(1-e)*v+miss[q]
    if i==j==5 and k==1:
        assert r==Q(19,25)
    for z in product([Q(t,5) for t in range(k+1)],repeat=2):
        actual=sum(c[x]*(1-z[x])*f[x][x]+(1-c[x]*(1-z[x]))*f[q][x] for x in range(2))
        assert actual>=r
        assert actual-r==sum(c[x]*(e-z[x])*(f[x][x]-f[q][x]) for x in range(2))
        n+=1
print(n,'merged reward identities passed; signal-only attack 3/4 versus 19/25')
