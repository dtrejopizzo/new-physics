from fractions import Fraction as F
count=0
for s in (1,2,4,20):
    g=F(s+1,2*s+4)
    for a in (F(1,12),F(1,5),F(3,10),F(2,5)):
        t=min(F(1,10),a*g)
        for p in range(15):
            for b in range(61):
                n=100
                if 5*p+b<=50 and 3*p+b<=n*g:
                    assert 4*p+(1-a)*b-50<=-t*n
                    assert 2*p+(1-a)*b-g*n<=-t*n
                else:
                    assert -p-a*b<=-t*n
                count+=1
for M in range(2,18):
    for K in range(M,4*M):
        tail=sum(F(2*M,(K+1+2*M*j)**2) for j in range(50))
        assert tail<=F(3,K)
print(count,'two-cutoff checks and finite boundary tail bounds')
