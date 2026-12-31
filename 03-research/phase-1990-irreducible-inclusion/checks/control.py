from fractions import Fraction as Q
from itertools import product
for n in range(1,7):
    parity=[(-1)**bin(x).count('1') for x in range(2**n)]
    assert set(parity)=={-1,1}
    assert all(sum((-1)**bin(x+t*2**n).count('1') for t in (0,1))==0 for x in range(2**n))
    # X_i X_j connects words of common parity. Single-site Z forces diagonality.
    commutants=[]
    for z in range(2**n):
        if all(((z>>i)^(z>>j))%2==0 for i,j in product(range(n),repeat=2)):
            commutants.append(z)
    assert commutants==[0,2**n-1]
count=0
for i,j in product(range(1,9),range(9)):
    z,y=Q(i,20),Q(j,20)
    R=1-z*z
    assert 0<=y*y/R<1
    assert y*y+(R-y*y)==R
    for k in range(-10,11):
        t=Q(k,10)
        assert (R-y*y)*(1-t*t)>=0
        assert (R+y*y*t*t-(R-y*y)*(1-t*t))**2>=4*R*y*y*t*t
        assert (abs(t+z)+abs(t-z))/4>=z/2
        count+=1
print('6 parity prefixes and',count,'binary center comparisons passed')
