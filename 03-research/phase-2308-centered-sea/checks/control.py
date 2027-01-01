from fractions import Fraction as F
for m in (8,16,32,64,128,256):
    L=m*m
    backbone=range(m,L,m)
    for i in range(1,L):
        assert i+2*m<L or i-2*m>0
        if i%m:
            j=(i//m+2)*m
            if j>=L:
                j=(i//m-1)*m
            assert j in backbone and m<=abs(i-j)<=2*m
    h=F(1,L)
    d=m*h
    assert d*d==h
    assert L*d*d*h**(-5)*h**8==h**3
    assert (h*h/d)**2==h**3
    assert h**3/d**2==h**2
print('six dyadic grids, all links and exposure powers checked')
