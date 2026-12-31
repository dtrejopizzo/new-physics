from fractions import Fraction as F
for L in range(65):
    D=2**L
    m=4**L.bit_length()
    total=0
    for i in range(L//2+1):
        r=2**i
        u=min(r,m)
        root=2**((u.bit_length())//2)
        assert u<=root**2<=2*u
        for j in range(i,L-i+1):
            s=2**j
            total+=s*(r//u)*root
    assert total<=10*D
    if L in (4,8,16,32,64):
        print('L, cap, weight/D',L,m,F(total,D))
