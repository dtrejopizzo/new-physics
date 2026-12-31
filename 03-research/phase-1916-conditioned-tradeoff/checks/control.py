from fractions import Fraction as Q
for k in [Q(10001,10000),Q(3,2),Q(2),Q(4),Q(100),Q(10**6)]:
    z=k+2
    y=Q(3,5)
    H=2+Q(16,25)*(k-1)
    assert ((k+1)/(4*k))**2<=Q(1,4)
    for j in [1,2,100]:
        t=(k-1)/(10*(k+1)*j)
        delta=t*t/(2*k*z)
        assert delta==(k-1)**2/(200*k*z*(k+1)**2*j*j)
        assert H-2*y*t>0
        assert (H-2*y*t)**2 >= (H+(k-1)*t/4)**2*(1-2*y*t+t*t)
        assert ((k-1)*t/4)**2/(4*k*z*z)>=(k-1)**2*delta/(100*k)
    print('condition',k,'three tilts pass')
