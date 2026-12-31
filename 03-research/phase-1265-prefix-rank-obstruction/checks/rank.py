from fractions import Fraction as F
count = 0
for n in range(8,257,4):
    m = n//2
    d = int(n**0.5)
    assert d*d<=n<(d+1)**2
    A = []
    for l in range(d):
        row = []
        for z in range(d):
            k = z+m//2-l
            assert 0<=k<=m
            row.append(int(2*k<=m))
        A.append(row)
    for i in range(d):
        for j in range(d):
            assert A[i][j]-(A[i-1][j] if i else 0)==int(i==j)
    for b in range(2,11):
        c = F(b-1,b)
        for i in range(d):
            for j in range(d):
                left, right = c*j-c/2, c*j
                mass = max(0,min(c*i,right)-left)
                assert mass == (c/2 if i>=j else 0)
                count += 1
print(count,"translated interval tests and 63 full-rank pass-through matrices")
