from fractions import Fraction as F
from math import factorial
def atan(n):
    return sum(F((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(24))
p=16*atan(5)-4*atan(239)
eps=F(20,5**49)
def series(x,odd):
    return sum((-1)**j*x**(2*j)/factorial(2*j+odd) for j in range(5))
def bracket(n,odd):
    y=(p+eps)/n
    return series(y,odd)-y**10/factorial(10+odd),series((p-eps)/n,odd)
M,D,N=502,6144,100000
h=(N-1).bit_length()
W=36000
c,_=bracket(D+1,0)
v,_=bracket(M+1,0)
a,_=bracket(W+1,0)
bound=N*(1-(c*v*a**h)**2)
print('scaled risk upper millionths',(bound*10**6).__ceil__())
print('height',h,'span',M-1+2*h*(W-1),'supply',(N-1)*(W-1))
print('qubit upper',h*(W-1).bit_length()+(M+h*(W-1)-1).bit_length())
assert bound<F('3.94')
# Preorder traversal with one pending right child at each open split.
def tree(n,width,depth=0):
    assert depth<=h and width<=M+depth*(W-1)
    assert width-1+depth*(W-1)<=M-1+2*h*(W-1)
    if n==1:
        return 1,0,0
    l=tree(n//2,width+W-1,depth+1)
    r=tree(n-n//2,W,depth+1)
    return l[0]+r[0],1+l[1]+r[1],max(l[2],1+r[2])
assert tree(N,M)==(N,N-1,h)
# Unnormalized integer amplitudes, including signed and endpoint inputs.
for u in [[1],[2,-1,3],[1,4,0,2],[0,1,0,0]]:
    for b in [[1],[1,2],[1,2,3,1]]:
        w=len(b)-1
        psi={(n+w-k,k):x*y for n,x in enumerate(u) for k,y in enumerate(b)}
        def corr(i,j):
            return sum(v*psi.get((l+i,r+j),0) for (l,r),v in psi.items())
        def adj(v):
            return sum(x*y for x,y in zip(v,v[1:]))
        assert corr(1,0)==adj(u)*sum(x*x for x in b)
        assert corr(0,1)==adj(u)*adj(b)
        assert corr(1,-1)==sum(x*x for x in u)*adj(b)
print('tree and split identities OK')
