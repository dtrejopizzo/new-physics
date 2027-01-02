from itertools import combinations
# integer pairs in Z[omega], omega^2+omega+1=0
def mul(x,y):
    a,b=x;c,d=y
    return a*c-b*d,a*d+b*c-b*d
def bar(x):return x[0]-x[1],-x[1]
def dot2(x,y):
    a,b=mul(x,bar(y))
    return 2*a-b
def add(x,y):return x[0]+y[0],x[1]+y[1]
P=[(1,0),(1,0),(0,1),(-1,-1)]
H=[[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1]]
out=[]
for a,b in combinations(H,2):
    def wedge(i,j):
        return mul(((a[i]*b[j]-a[j]*b[i])//2,0),mul(P[i],P[j]))
    z=(0,0)
    for j,sign in enumerate([-1,1,-1],1):
        k,l=sorted({1,2,3}-{j})
        z=add(z,mul((sign,0),mul(wedge(0,j),bar(wedge(k,l)))))
    out.append(z)
print('twice slopes before division by six:',out)
print([[dot2(x,y) for y in out] for x in out])
assert out==[(-1,1),(-1,-2),(2,1)]
assert all(dot2(x,y)==(6 if x==y else -3) for x in out for y in out)
from fractions import Fraction as F
for bits in range(8):
    z=(0,0)
    for i,(j,k) in enumerate(combinations(range(3),2)):
        if bits>>j&1 and bits>>k&1:z=add(z,out[i])
    assert F(4,9)**2*dot2(z,z)/2<=F(16,27)
assert sum([1,-1,-1,1])==sum(i*x for i,x in enumerate([1,-1,-1,1]))==0
print('Gram, eight word norms and two drift moments OK')
