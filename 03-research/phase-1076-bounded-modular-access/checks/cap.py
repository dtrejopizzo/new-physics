from fractions import Fraction as Q
assert Q(3,2)**2>Q(13,6) and Q(3,2)**2>Q(7,6)
for n in (4,16,64,128):
    S=(2+Q(1,n))*(1-Q(4)**(-n))/3+2*Q(4)**(-n-1)
    assert Q(1,2)<=S<=1
    for m in range(2,n+1,2):
        a=sum(Q(4)**(i-n-1) for i in range(1,m+1))/m
        assert a<Q(1,3*m) and (2+2*a+Q(m,n))<16*S
        assert sum(4**i for i in range(1,m+1))<=m*4**m
        assert sum((-1)**i for i in range(m))==0
    print(n,n//2,Q(2,n),2**n)
