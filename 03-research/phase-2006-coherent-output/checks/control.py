from fractions import Fraction as Q
def outer(x):
    return [[Q(u*v) for v in x] for u in x]
def marginal(B):
    return [[sum(B[2*i+t][2*j+t] for t in range(2)) for j in range(2)] for i in range(2)]
def diff(A,B):
    return [[x-y for x,y in zip(a,b)] for a,b in zip(A,B)]
I=[[1,0],[0,1]]
P=outer([0,2,1,0])
N=outer([1,0,0,0])
N=[[3*x for x in row] for row in N]
assert marginal(diff(P,N))==I and marginal(N)==[[3,0],[0,0]]
s=[Q(1,2),Q(1,2),1,1]
assert P[1][2]*s[1]!=P[1][2]*s[2]
W=[[s[i]*x*s[j] for j,x in enumerate(row)] for i,row in enumerate(P)]
assert marginal(W)==I and W==outer([0,1,1,0])
print('noncommuting repair OK')
for L,q in ((32,32),(128,128),(512,512)):
    # sqrt(2) < 3/2, sqrt(q) >= 4
    beta=Q(6,4*q**3)
    assert beta**2>=Q(32,q**7)
    root=Q(1,q)
    assert root**2>=beta
    cap=Q(1,L)+root+beta
    assert cap<1-Q(1,q)
    print(L,q,cap,1-Q(1,q))
