from fractions import Fraction as F
from itertools import product
for x,y,z in product(range(-3,4),repeat=3):
    a,b,c=F(8+x,16),F(8+y,16),F(z,16)
    det=a*b-c*c
    # Product of independent mixed modes after diagonalization.
    p,q=a-det,b-det
    assert (p-q)/2==(a-b)/2 and p*q-c*c==det*(1-a-b+det)
    u,v=F(x,4),F(y,4)
    assert 2*((u*u-v*v)/2)**2+2*(u*v)**2==(u*u+v*v)**2/2
print("343 local block and rank-one identities")
for t in (F(9,10),F(19,20),F(49,50)):
    for occ in (0,F(1,2),1):
        nu=(1-t)*occ
        a=t+nu
        p=a*(1-nu)+(1-a)*nu
        # Average over the two possible input occupations.
        assert (a*(1-nu)+(1-a)*nu)/2==p/2
        assert p>=t
        beta=p**8
        U=F(1920,25000)*beta/t**16
        info=F(25000*15,128)*t**16/beta
        assert U*info==225
        print(t,occ,"upper millionths",-(-U*10**6//1))
