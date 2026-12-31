from fractions import Fraction as F
N=100000
pi2=F(22,7)**2
def gap(M,d,r):
    gray=[i^(i>>1) for i in range(M)]
    assert len(set(gray))==M
    for k in (1,2):
        assert all(bin(gray[i]^gray[(i+k)%M]).count('1')==k for i in range(M))
    h=F(1,d)
    eps=F(N//2,r)
    sixth=h**4*(15*N**2+100*N+32)/36
    pointer=(eps+pi2/M**2+2*pi2/M**3)/(N*h*h)+2*eps+pi2/M**2
    second=32*h*h*(F(M*M+2,12)-F(M*M,2)/pi2)
    return F(139,100)-F(8,1000)-sixth-pointer-second
for M,d,r in [(128,1024,50000000),(128,1024,25000000),(64,800,50000000),(8192,65536,50000000)]:
    v=gap(M,d,r)
    print(M,d,r,'lower rounded down in millionths',int(v*10**6//1))
assert gap(64,800,50000000)>F(1338,1000)>F(4,3)
assert gap(128,1024,50000000)>F(1342,1000)
assert gap(128,1024,25000000)<F(4,3)
assert gap(8192,65536,50000000)<0
assert 1*F(3,2)-F(1,2)==1 and F(3,2)>1
