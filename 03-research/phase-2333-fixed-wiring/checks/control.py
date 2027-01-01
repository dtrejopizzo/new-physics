from fractions import Fraction as F
from itertools import product
words=list(product((0,1),repeat=4))
def c(u):
    return F((u[0]+u[1])*(u[2]+u[3]),4)
pairs=list(product(range(2),repeat=2))
for u in words:
    for r,s in pairs:
        q=u[r]*u[2+s]
        assert q>=2*c(u)-1
        assert q>=c(u)-F((u[0]!=u[1])+(u[2]!=u[3]),2)
for j in range(1,10):
    weights=[1+(i*j)%17 for i in range(16)]
    C=sum(w*c(u) for w,u in zip(weights,words))
    Q={(r,s):sum(w*u[r]*u[2+s] for w,u in zip(weights,words)) for r,s in pairs}
    for x in words:
        total=0
        for w,u in zip(weights,words):
            z=[a*(1-b) for a,b in zip(u,x)]
            total+=w*sum((-1)**(r+s)*C*z[r]*z[2+s]/Q[r,s] for r,s in pairs)
        assert total==C*(x[0]-x[1])*(x[2]-x[3])
    k=F(j,20)
    law=[(k,(0,1,1,1)),(k,(1,1,0,1)),(1-2*k,(0,0,0,0))]
    assert sum(w*c(u) for w,u in law)==k
    assert all(u[0]*u[2]==0 for w,u in law)
print("64 pair bounds, 144 score identities, 9 erasure laws")
