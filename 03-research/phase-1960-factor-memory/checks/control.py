from fractions import Fraction as Q
for n in range(1,7):
    N=2**n
    for x in range(N):
        mid=sum((1 if x & (1<<(n-i)) else -1)*Q(1,2**(i+1))
                for i in range(1,n+1))
        assert mid==Q(2*x+1-N,2*N)
        for y in range(N):
            assert sum((-1)**(bin((x^y)&z).count("1")) for z in range(N))==N*(x==y)
            assert abs(x-y)<=1+N*abs(mid-Q(2*y+1-N,2*N))
for r in range(1,9):
    for d in range(2,1026):
        n=8
        while 2**((n-8)*r)<d:
            n+=1
        assert 2**(n*r)<=512**r*d
        k=0
        while 2**(1+(k+1)*r)<=d:
            k+=1
        assert 2**(1+k*r)<=d<2**(1+(k+1)*r)
print("5460 Walsh and bin pairs, 8192 coherent dimension cases passed")
