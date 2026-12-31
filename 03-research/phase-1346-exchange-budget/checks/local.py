from fractions import Fraction as F
from itertools import product
def pair(z,l,v):
    s=[[F(1,3),z,F(1,32)],[z,F(1,3),0],[F(1,32),0,F(1,3)]]
    return {(i,j,k,h):s[i][k]*s[j][h]*[1,l,v][abs(j-h)]*(i+j==k+h)
            for i,j,k,h in product(range(3),repeat=4)}
r=F(1,16)
for u in (F(0),F(1,8),F(1,2)):
    l=F(1,4)
    a=pair((1+u)*r,l/(1+u)**2,0)
    assert a==pair(r,l,0)==pair(-r,l,0)
    assert sum(a[i,j,j,i] for i,j in product(range(3),repeat=2) if abs(i-j)==1)==2*l*r*r
    assert pair((1+u)*r,0,0)==pair(r,0,0)
for ls in ([F(1)]*3,[F(1,2)]*12,[F(1),F(1,2),F(0)]):
    b=sum(l*l for l in ls)
    assert sum(l*2*l*r*r for l in ls)/(2*b)==r*r
    print('pairs',len(ls),'effective',b)
