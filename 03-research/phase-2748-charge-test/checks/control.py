"""Rational polarization and sign tests for the charge equation."""
from fractions import Fraction as F
from itertools import product
I=range(4)
def response(t,u,f):
    d=[t,u,-t,-u]
    h=[u/(2*f-u),t/(2*f-t)]
    h+= [-x for x in h]
    w=[1/(x*y) for x,y in zip(d,h)]
    # Real test data, transpose symmetry in the D metric.
    L=[[F(0) for i in I] for j in I]
    for i in I:
        for j in range(i):
            L[i][j]=F(2*i-j+1,7)
            L[j][i]=-L[i][j]*d[i]/d[j]
    Y=[[(h[j]-h[i])*L[i][j] for j in I] for i in I]
    def sign(i,j):return 1 if d[i]*d[j]>0 else -1
    # Vary the positive response by column, with nonzero cross terms.
    def A(i,k,j):return F((i+j+1)*(k+j+1),23)+(i==k)
    B=[[sum(A(i,k,j)*Y[k][j] for k in I) for j in I] for i in I]
    lhs=rhs=F(0)
    for i,j in product(I,repeat=2):
        s=sign(i,j)
        assert Y[j][i]*d[j]==Y[i][j]*d[i]
        if h[i]==h[j]:
            assert not Y[i][j] and L[i][j]+L[j][i]==0
        else:
            c=(1-d[i]/d[j])/(h[j]-h[i])
            assert c*Y[i][j]==L[i][j]+L[j][i]
            assert c/h[i]<0
            if s==1:
                a,b=abs(d[i]),abs(d[j])
                ratio=-(1-a)/h[i]**2/(1-abs(h[j]))/(c/h[i])
                assert ratio==f*(1-a)/(f-a)<1
        lhs+=s*w[j]*Y[i][j]/h[i]*(h[i]*B[i][j]+h[j]*B[j][i])
        rhs+=2*s*w[j]*Y[i][j]*sum(A(i,k,j)*Y[k][j] for k in I if sign(k,j)==s)
    assert lhs==rhs
grid=[F(1,100),F(2,3),F(4,5),F(99,100),F(1)]
for t,u,f in product(grid,grid,[F(10001,10000),F(111598,100000),F(3,2)]):
    response(t,u,f)
print('75 exact sign, ratio and cancellation cases including repeated and endpoint blocks')
f=F(111598,100000)
a=F(68,100)
b=F(96,100)
assert 2*f*(a/(2*f-a))**2/(f-a)<F(983,1000)
assert 2*(1-b)*(2*f-b/2)/(f-b)<F(899,1000)
print('low < .983 and high < .899')
