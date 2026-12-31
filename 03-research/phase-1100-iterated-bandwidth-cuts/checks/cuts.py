from fractions import Fraction as Q
for N in (16,31,64,127,256,1024):
    for m in range(1,N//4+1):
        cuts=list(range(N,2*N+1,2*m+1))
        assert len(cuts)==1+N//(2*m+1)
        assert 3*m*len(cuts)>=N and cuts[-1]+m<3*N
        assert all(y-m==x+m+1 for x,y in zip(cuts,cuts[1:]))
        assert m+1<=2**m
    r=4*N
    assert Q(1,(r-1)*4**(r-1))+Q(1,(r-2)*4**(r-2))<=Q(1,4**(r-2))
    print(N,N//4,1+N//3,4*N)
