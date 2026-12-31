from fractions import Fraction as Q
from itertools import product,combinations
pairs=list(combinations(range(3),2))
rays=[(1,x,y) for x,y in product((-1,1),repeat=2)]
c=Q(1,8)
l=(1,-1,0)
for i,j in pairs:
    for a in range(3):
        for b in range(3):
            v=sum(c*Q(2,3)*s[i]*s[j]*s[a]*s[b]/4 for s in rays)
            assert v==c*Q(2,3)*({a,b}=={i,j})
for n in (2,4,16,128):
    z=Q(1,n)
    value=sum((2*c*Q(1,3)*(1+h*z*(l[i]+l[j])/2))**2/2 for h in (-1,1) for i,j in pairs)
    assert value-4*c*c/3==2*c*c*z*z/9
    print(n,value,value-4*c*c/3)
