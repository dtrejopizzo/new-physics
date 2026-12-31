from fractions import Fraction as Q
for i in range(1001):
    l=Q(i,1000)
    A=max(Q(1),(20*l*l+2*l)/(11+2*l))
    y=l/A
    h=max(Q(0),(12*y/(1+2*y)-1)/9)
    Z=4*(1-2*h)/(9*(1-2*h)+1)
    T=8*l*l*h/(9*h+1)
    F=Q(2,5)+Q(20,27)*max(Q(0),y-Q(1,10))**2
    assert A*A*Z+T==A*A*F
    if A>1:
        assert T==A*Z and 20*l*l>11
        a,b=Z,T
    else:
        assert T<=Z and 20*l*l<=11
        a=b=(Z+T)/2
    assert 1/a+1/b==(A+1)**2/(A*A*F)
g=Q(1499,1500)
assert 100000*(1-g)**2<g*g
assert Q(16,75000)+Q(4,10**7)<Q(214,10**6)
print('1001 exact allocations and narrow interval risk OK')
