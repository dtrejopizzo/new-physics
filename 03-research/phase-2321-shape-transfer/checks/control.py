from fractions import Fraction as F
for r in range(1,13):
    K=2**(5*r)
    for j in range(r+1):
        h=F(1,2**(4*j))
        J=K//2**(5*j)
        assert J**4 == K**4*h**5
        assert J**2/(K**2*h**2)<=1
        assert J**2/(K**4*h**3)<=h**2
        assert K**4*h**5>=1
    assert K**4*h**5==1
    print(K,r+1)
