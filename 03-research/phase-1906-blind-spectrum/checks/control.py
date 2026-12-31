from fractions import Fraction as Q
from itertools import combinations
rows=[(1,1,1,1),(1,1,-1,-1),(1,-1,1,-1),(1,-1,-1,1)]
counts=[0,0,0]
for x,y in combinations(rows,2):
    assert sum(i*j for i,j in zip(x,y))==0
    l,r,s,t,m,n=[x[i]*y[j]-x[j]*y[i] for i,j in [(0,1),(2,3),(0,2),(1,3),(0,3),(1,2)]]
    assert l*r==s*t-m*n
    if not l*r:
        assert l==r==0
        counts[0]+=1
    else:
        assert abs(l*r)==4 and s==-t and m==-n and s*s+m*m==4
        counts[1+int(s==0)]+=1
assert counts==[2,2,2]
w=(Q(19,20)**2+Q(1,20)**2)**2
a=2*Q(3,40)**2*Q(1,100)
new=(1/(w-a)+1/w)/2
old=(1/(w-a)+1/(w+a))/2
assert new>old>1/w
print('dark U V',counts,'relative Fisher gain over splitters',new/old-1)
