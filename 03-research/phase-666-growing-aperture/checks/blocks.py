from fractions import Fraction as F
for L in range(13):
    D=2**L
    cost=0
    for i in range(L//2+1):
        r=2**i
        for j in range(i,L-i+1):
            s=2**j
            cost+=2**((i+1)//2)*s
            if L<=6:
                pairs=[(a,(a+t)%s) for t in range(s) for a in range(r)]
                assert len(set(pairs))==r*s
    assert cost<=8*D
    N=D**4
    assert F(1,D**2)==F(D*D,N)
    print(L,D,cost)
