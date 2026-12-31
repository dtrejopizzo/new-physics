from fractions import Fraction as F
P=F(22,7)
assert (1-P**2/96)**2/2>F(2,5)
assert F(4,9)+F(1,4)<1
for n in [2,3,4,8,16,32]:
    b2=F(1,2*n)
    assert sum(2*(n-j)-1 for j in range(n))==n*n
    for j in range(n):
        a2=1-j*b2
        assert a2>F(1,2)
        assert a2*b2>=F(n+1,4*n*n)
        for k in range(1,n-j):
            L=2*(n-j)-1
            assert 2*k<L
            assert [v for v in range(j+1-n,n-j) if (v-k)%L==0]==[k]
    N=100000
    p=F(2,5)*F(4,5)
    t=F(1,N+1)/p
    u=t/(N+2)/p
    risk=9*n*P**2/4*(2*n-1)*(t+3*u)+2*u
    print('bands',n,'reports',n*n+1,'HS squared upper millionths',-(-risk*10**6//1))
