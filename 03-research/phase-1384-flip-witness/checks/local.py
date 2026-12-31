for t in range(1,1025):
    r=t
    while r:
        d=r&-r
        assert all((j&-j)<=j-r+d for j in range(r-d+1,r+1))
        r-=d
for n in range(4,1025):
    d=1
    while d*4<=n:
        assert 4*sum(bool(t&d) for t in range(n))>=n
        d*=2
for t in range(1,11):
    for s in range(2**t):
        for i in range(t):
            a=2*((s>>i)&1)-1
            S=2*bin(s).count("1")-t
            T=2*bin(s^(1<<i)).count("1")-t
            assert a*(S-T)==2
print('1024 covers, digit counts through 1024, flip pairs through 10 spins')
