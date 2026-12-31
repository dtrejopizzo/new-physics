from fractions import Fraction as F
from itertools import product
grid=[F(i,16) for i in range(17)]
count=0
for p,a,b in product(grid[1:-1],grid,grid):
    if not a+b:
        continue
    r=p*a+(1-p)*b
    assert p*(1-p)*(a+b)<=r
    assert p*(1-p)*(a-b)**2/r <= 2*(a-b)**2/(a+b)
    count+=1
print('binary rows',count)
for i in range(1,65):
    u=F(i,4096)
    assert 2*10*u<=F(1,2)
    assert 2*10*u*8*u+4*u<=8*u
    assert 8*u+2*u<=10*u
    for j in range(65):
        vote=F(j,64)
        assert vote**2 <= 4*(vote**2/2)
print('weak recursion grids',64)
for m in range(2,90):
    for L in range(2,m+1):
        assert (m+L-1)//L<=F(2*m,L)
print('terminal block counts OK')
