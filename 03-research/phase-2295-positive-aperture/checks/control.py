from fractions import Fraction as F
assert (1-F(2,15))**2>F(3,4)
count=0
for L in (1,2,7,64,1024):
    s=64*L
    for a in (s//16,6*s//16):
        for j in range(a+L,a+2*L):
            assert min(j-a,a+s//16-j)>=L
    cost=2*(20*s)**2
    for B in (200,1000,10**12):
        alpha=min(F(1,4),F(B-100,cost))
        assert 100+alpha*cost<=B
        assert (1-alpha)*F(3,4)>F(1,2)
        for N in (0,1,L**10):
            assert F(N,L**12)<=F(1,L**2)
            count+=1
print(count,'exact budget and scale controls')
