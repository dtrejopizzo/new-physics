from fractions import Fraction as F
from itertools import product
words=list(product(range(2),repeat=4))
pairs=list(product(range(2),repeat=2))
wrong=0
for j in range(1,10):
    gains=[1+(i*j)%7 for i in range(16)]
    B=[sum(g*u[r]*u[2+s] for u,g in zip(words,gains)) for r,s in pairs]
    avg=F(sum(B),4)
    W=[avg/b for b in B]
    for x in words:
        scores=[0]*4
        for u,g in zip(words,gains):
            a,b,c,d=[i*(1-k) for i,k in zip(u,x)]
            z=[a*c,-a*d,-b*c,b*d]
            scores=[t+g*y for t,y in zip(scores,z)]
            A,H,J,K=W
            assert sum(w*y for w,y in zip(W,z))==A*(a-b)*(c-d)-(H-A)*(a-b)*d-(J-A)*b*(c-d)+(K-J-H+A)*b*d
        target=avg*(x[0]-x[1])*(x[2]-x[3])
        assert sum(w*t for w,t in zip(W,scores))==target
        wrong+=sum(scores)!=target
assert wrong>0
print("basis identities",9*16**2,"weighted histories",9*16,"unweighted failures",wrong)
