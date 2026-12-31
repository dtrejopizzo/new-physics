from itertools import product
paths = modes = 0
for m in range(1,16):
    for shifts in product(range(-2,3),repeat=3):
        s = (0,0)+shifts
        sent = 0
        for i in range(4):
            c = (i+1)*m//2-i*m//2+s[i+1]-s[i]
            if not 0<=c<=m:
                break
            for t in range(1,m+1):
                y = t*c//m-(t-1)*c//m
                assert y in (0,1)
                sent += y
            assert sent == (i+1)*m//2+s[i+1]
            paths += 1
for k in range(1,25):
    degree = 4*(k+2)
    for d in range(2,65):
        for bound,size in [(degree+1,2*(degree+2)),(degree+3*d,3*d+degree+1)]:
            for freq in range(-bound,bound+1):
                assert (freq%size==0)==(freq==0)
                modes += 1
print(paths,"feasible block prefixes,",modes,"character tests")
