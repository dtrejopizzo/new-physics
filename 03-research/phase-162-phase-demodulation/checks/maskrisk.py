from fractions import Fraction as F
n=50000
p=F(1,2)
bound=8*(24/(1-p)+64*F(29,100)/p)/n/F(9,10)**2
print('risk below',bound,'preparations',2*n)
assert bound<F(17,1000)
# Exact arithmetic in Z[w]/(w^2+w+1) for the three-point phase code.
roots=[(1,0),(0,1),(-1,-1)]
for i in range(3):
    for j in range(3):
        v=[roots[((i-j)*k)%3] for k in range(3)]
        assert tuple(map(sum,zip(*v)))==((3,0) if i==j else (0,0))
