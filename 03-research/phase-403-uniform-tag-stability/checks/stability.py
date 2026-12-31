from fractions import Fraction as F
nodes=[F(1,10),F(1,2),F(9,10)]
def basis(i,p):
    a,b=[n for j,n in enumerate(nodes) if j!=i]
    return (p-a)*(p-b)/((nodes[i]-a)*(nodes[i]-b))
C=0
for i,n in enumerate(nodes):
    a,b=[v for j,v in enumerate(nodes) if i!=j]
    m=max(abs(basis(i,p)) for p in [0,1,(a+b)/2])
    root=F(1,2) if i==1 else F(3,10)
    assert root**2==n*(1-n)
    C+=2*m*max(n,1-n)**2/root
print('constant',C)
for exp in [10,15,20]:
    eps=F(1,10**exp)
    # ceiling of 4*(C*sqrt(eps)/4)^(2/5) in millionths
    lo,hi=0,10**6
    while hi-lo>1:
        j=(lo+hi)//2
        if F(j,10**6)**5>=64*C*C*eps: hi=j
        else: lo=j
    assert F(lo,10**6)**5<64*C*C*eps<=F(hi,10**6)**5
    print('epsilon',eps,'uniform upper millionths',hi)
