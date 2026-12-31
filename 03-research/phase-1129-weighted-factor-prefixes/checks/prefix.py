from fractions import Fraction as Q
f=[Q(1,2**j) for j in range(1,10)]
l=[Q(1,3),Q(1,5),Q(1,11)]
for j in l:
    for k in l:
        for t in f:
            cuts=[x*j/(x*j+t*k) for x in f]
            grid=sorted([Q(0),Q(1)]+cuts)
            total=[Q(0)]*len(f)
            for a,b in zip(grid,grid[1:]):
                mask=[x*j >= (a+b)/(2-a-b)*t*k for x in f]
                assert mask==sorted(mask,reverse=True)
                total=[v+(b-a)*m for v,m in zip(total,mask)]
            assert total==cuts
print('81 moving prefixes, 729 exact multiplier entries')
