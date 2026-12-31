from fractions import Fraction as F
from itertools import combinations
V=[(2,3,-1,-6),(1,6,-3,2),(3,-3,4,-4),(5,3,-4,0)]
V+= [v[2:]+v[:2] for v in V[::-1]]
def col(v):
    a,b,c,d=v
    return [50,a*a-b*b,2*a*b,c*c-d*d,2*c*d,a*c+b*d,a*d-b*c,a*a+b*b]
def solve(indices):
    n=len(indices)
    A=[[F(col(V[j])[i]) for j in indices]+[F(50 if i==0 else 25 if i==7 else 0)] for i in range(n)]
    for i in range(n):
        k=next((k for k in range(i,n) if A[k][i]),None)
        if k is None:return None
        A[k],A[i]=A[i],A[k]
        A[i]=[x/A[i][i] for x in A[i]]
        for j in range(n):
            if j!=i:A[j]=[x-A[j][i]*y for x,y in zip(A[j],A[i])]
    return [r[-1] for r in A]
assert min(solve(range(8)))>0
ends=[]
for S in combinations(range(8),7):
    p=solve(S)
    if p and min(p)>=0:
        assert min(p)>0
        ends.append(sum(x*col(V[j])[-1] for j,x in zip(S,p)))
assert sorted(ends)==[F(565,23),F(585,23)]
L=F(21,20)
assert L-1/L>0
c=F(3,4)
eps=F(1,1000)
centers=[]
for i,(a,b,m,n) in enumerate(V):
    assert a*a+b*b+m*m+n*n==50
    assert max(a*a+b*b,m*m+n*n,L**2*m*m+n*n/L**2)<50
    y=F(i+1,50)
    assert y>eps and c+y+eps<1 and 2*c+y-eps>1
    centers.extend([y,c-y,c+y])
assert min(abs(a-b) for a,b in combinations(centers,2))>2*eps
e=F(2,115)
assert sorted(ends)==[25*(1-e),25*(1+e)]
print('contacts',len(V),'response scale',L,'wait',c)
print('extreme masses',*sorted(ends),'relative split',e)
print('determinant squared ratio',1-e*e)
