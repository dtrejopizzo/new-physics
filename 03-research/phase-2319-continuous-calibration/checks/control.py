from fractions import Fraction as F
for r in range(2,13):
    K=2**(3*r)
    total=0
    for j in range(1,2*r+1):
        h=F(1,2**j)
        J=K*h
        assert J.denominator==1
        assert J**2/(h**2*K**4)==F(1,K**2)
        total+=1/(K**4*h**3)
    assert total<=F(8,7*K**2)
    assert F(2**(10*r),8**(5*r))<=F(1,2**(4*r))
    print(K, total*K**2)
