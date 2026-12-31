from fractions import Fraction as F
for d in (4,16,64,256,1024):
    k=d*d+d+3
    assert 3*k-6 == k*(k-1)//2-(k-3)*(k-4)//2
    for i in range(1,d+1):
        assert F(1,4) <= F(4*d+i,d)/16
    assert F(1,2*d)**2 == 4*F(1,d*d)/16
    x,y=F(1,d),F(1,d*d)
    a=min(x,y)
    z=2*a/(x+y)
    assert (x+y)*z==2*a and 0<z<=1
    print(d,'signed support dimension',3*k-6,'filter coefficient',z)
