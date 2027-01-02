from fractions import Fraction as F
q,v=F(96,625),F(2,5)
cut=q*F(1,25)*F(25,49)/2
c=cut/(q*v**4)
from functools import lru_cache
def cap(i,j):
    k=i+j
    if k<=1: return F(i)
    D,b,P=(F(92,100),F(16,100),i) if k==2 else (F(88,100),F(25,100),i+F(24,100))
    return (P+b*i*j/D)**2/(D*D-b*b)
@lru_cache(None)
def bound(n,a,b):
    if not n: return F(0)
    return max(F(0),*[(1-q)*bound(n-1,a,b)+q*(cap(i,j)-c+bound(n-1,j+1,i)) for i,j in [(a,b),(b,a)]])
print('three uses after a hit',bound(3,1,0),'threshold',c)
assert bound(3,1,0)<c and bound(4,0,0)==0
for m in (4,5):
    I=m*q*q*v**4/((1+q*m)*(1+(m-1)*q*v*v/2))
    print(m+1,I,I/cut)
    assert (I>cut)==(m==5)
