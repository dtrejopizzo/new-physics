from itertools import product
roots=((1,0),(0,1),(-1,0),(0,-1))
for x,y,m,n,p,q in product(range(4),repeat=6):
    lag=x-y
    first=m*lag+p-q
    second=n*lag+p-q
    assert (first-(m-n)*lag-second)%4==0
    assert (m*lag-m*x+m*y)%4==0
    assert ((m+1)-(n+1))%4==(m-n)%4
print("cycle tuples",4**6)
for z in (-1,0,1):
    for p in range(4):
        a,b=roots[(p+z)%4]
        c,d=roots[p]
        assert b*c-a*d==z
print("signed products",12)
