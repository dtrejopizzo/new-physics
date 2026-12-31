from fractions import Fraction as Q
from itertools import product
vs=[(i,j,i*j) for i,j in product((-1,1),repeat=2)]
for i,j in product(range(3),repeat=2):
    assert sum(v[i]*v[j] for v in vs)==4*(i==j)
for v in vs:
    assert all(sum(v[i]*v[j]*v[j] for j in range(3) if i!=j)==2*v[i] for i in range(3))
for m in (3,9,27,81):
    w=[Q(1,2**j) for j in range(m)]
    # A = uu* with u_i=w_i/2, X divided by r.
    u=[z/2 for z in w]
    x=[[2*a*b/(s+t) for b,t in zip(u,w)] for a,s in zip(u,w)]
    for i,j in product(range(m),repeat=2):
        assert (w[i]+w[j])*x[i][j]==2*u[i]*u[j]
    tr=sum(x[i][i] for i in range(m))
    assert tr==sum(a*a/s for a,s in zip(u,w))<1
    print(m,tr)
