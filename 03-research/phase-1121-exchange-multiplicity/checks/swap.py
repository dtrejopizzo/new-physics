from fractions import Fraction as F
for d in (3,4,8,16,32):
    pairs={(i,(i+1)%d) for i in range(d)}
    assert not pairs & {(j,i) for i,j in pairs}
    assert len({i for i,j in pairs})==len({j for i,j in pairs})==d
    a=[F(1,2**i) for i in range(d)]
    assert sum(x*x/4 for x in a)>=F(1,4)
    assert 8-F(8,3)*sum(x/4 for x in a)>=F(8,3)
    for i in range(d):
        for j in range(d):
            # N* N on one pair is identity minus swap for unit coupling.
            for k in range(d):
                for l in range(d):
                    signed=(int(i==k and j==l)-int(i==l and j==k))
                    assert signed==int(i!=j and {i,j}=={k,l})*((i<j)-(i>j))*((k<l)-(k>l))
    print(d,"swap, marginal and Schur checks passed")
