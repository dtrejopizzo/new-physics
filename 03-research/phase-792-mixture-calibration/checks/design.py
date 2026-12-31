from fractions import Fraction as F
from itertools import product,permutations
from math import factorial
d=3
rows=list(product([F(0),F(1,1000),F(1)],repeat=d))
floor=F(1,10**8)
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def det(a,b,c):
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))
def check(w):
    P=[floor+dot(w,x) for x in rows]
    v=[F(0)]*d
    left=set(range(d))
    for _ in range(d):
        H=[floor+dot(v,x) for x in rows]
        j=min((i for i,x in enumerate(rows) if max(x[k] for k in left)>0),
              key=lambda i:H[i]/max(rows[i][k] for k in left))
        x=rows[j]
        k=max(left,key=lambda z:w[z]*x[z])
        if P[j]<=2*H[j]: k=max(left,key=lambda z:x[z])
        v[k]=P[j]/x[k]
        left.remove(k)
    H=[floor+dot(v,x) for x in rows]
    assert all(p<=h<=343*p for h,p in zip(H,P))
    # squared volumes avoid square roots
    A=[rows.index(tuple(F(i==j) for i in range(d))) for j in range(d)]
    def vol(a):
        i,j,k=a
        return det(rows[i],rows[j],rows[k])**2/(H[i]*H[j]*H[k])
    while True:
        b=max((A[:i]+[j]+A[i+1:] for i in range(d) for j in range(len(rows))),key=vol)
        if vol(b)<=vol(A):break
        A=b
    assert all(vol(A[:i]+[j]+A[i+1:])<=vol(A) for i in range(d) for j in range(len(rows)))
for w in product([F(0),F(1,10**6),F(1,7)],repeat=d):
    check(w)
print('27 positive-cone examples, 27 rows each, scale and volume comparisons OK')
print('16-coordinate crude tree plus basis cap',sum(factorial(16)//factorial(i) for i in range(1,17))+16*factorial(16))
