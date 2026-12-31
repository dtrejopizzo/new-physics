from fractions import Fraction as Q
for j in range(1,257):
    k=2*j+1
    vals=[]
    for u in range(4):
        y=k+1
        v=1
        for h in range(1,5):
            y+=1 if h==u+1 else -1
            if h<4: v*=h*k+y*y-(k+1)**2
        vals.append(Q(1,v))
    assert vals==[Q(i,6*k*(k*k-1)) for i in (1,-3,3,-1)]
for m in range(2,8):
    n=2**m
    for x in range(1,n):
        assert sum((-1)**(bin(x&z).count("1")) for z in range(n))==0
    for b in range(m):
        assert sum((x>>b)&1 for x in range(1,n))%2==0
    print(m,n-1,m*n,n+1)
