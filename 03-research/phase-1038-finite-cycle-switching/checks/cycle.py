from fractions import Fraction as F
count=0
# Unit delay cells: square Hilbert-Schmidt differences of a translated
# plateau on each causal lag. This checks overlap counting only.
for n in range(2,45):
    for h in range(1,n+4):
        for lag in range(n):
            cell=set(range(lag,n))
            shifted=set(range(lag+h,n+h))
            d=len(cell^shifted)
            assert d==2*min(h,n-lag)
            assert abs(d-2*min(h,n))<=2*lag
            count+=1
for j in range(1,51):
    gamma=F(j,5)
    assert 4*gamma**2/(2*gamma)==2*gamma
    assert 4*gamma**2/(2*gamma)**2==1
print(count,'translated plateau identities and 50 exponential moment checks')
