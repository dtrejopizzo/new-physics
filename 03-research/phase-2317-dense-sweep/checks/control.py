for m in range(1, 11):
    edges = 0
    for word in range(1 << m):
        sites = [4*i+1+2*((word>>i)&1) for i in range(m)]
        for i in range(m):
            count = sum(k > 4*i+2 for k in sites)
            assert count-(m-i-1) == ((word>>i)&1)
            edges += (word ^ (1<<i)) > word
    assert edges == m*(1<<(m-1))
    print(m, edges)
