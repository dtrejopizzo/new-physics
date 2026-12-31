from fractions import Fraction as Q
assert 5**25 > 2**34 * 3**15
assert 4096**100 < 2*4095**100
assert 8*4096 <= 65536 and 12*4095 <= 65536
pairs = masks = 0
for m in range(1,8):
    z = [sum((-1)**((x>>i)&1)*4**(m-i-1) for i in range(m)) for x in range(2**m)]
    for x in range(len(z)):
        for y in range(x):
            t = ((x^y)&-(x^y)).bit_length()
            assert 3*abs(z[x]-z[y]) >= 4*4**(m-t)
            pairs += 1
    for j in range(1,m+1):
        assert sum(Q(4**min(i,j),2**i) for i in range(1,m+1) if i!=j) < 2**(j+1)
        for i in range(1,m+1):
            for d in range(2**m):
                bit = 1<<(i-1)
                target = 1<<(j-1)
                mask = (1<<j)-1
                assert (((d^bit)&mask)==target) == ((d&mask)==(target^(bit if i<=j else 0)))
                masks += 1
print('integer tests pass, pairs',pairs,'selector tests',masks)
