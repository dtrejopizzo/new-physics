from fractions import Fraction as F
from itertools import product
from math import comb
count=0
for m in range(9):
    for a in range(9-m):
        for s in range(8-m-a+1):
            rows={}
            for h,j in product(range(m+1),range(a+1)):
                k=2*m+2*h+4*j+s
                if k<8:
                    rows.setdefault(k,[]).append((h,j))
            for k,r in rows.items():
                assert len(r)==1
                h,j=r[0]
                if 0<h<m:
                    assert (m,h,j)==(2,1,0) and k in (6,7)
                    count+=1
assert 4*4*2*2*2*F(1,36)==F(32,9)
for i in range(101):
    r=F(i,100)
    # At zero phase L=iK and rho=A/2. Verify (AK+KA)/4=K/2.
    K=[[0,r],[-r,0]]
    A=[[1,r],[r,1]]
    for x,y in product(range(2),repeat=2):
        assert sum(A[x][k]*K[k][y]+K[x][k]*A[k][y] for k in range(2))==2*K[x][y]
        assert -sum(K[x][k]*K[k][y] for k in range(2))==r*r*(x==y)
print('Low-sector count classes',count,'score checks',101,'C0',comb(32,6)+64*comb(32,8))
