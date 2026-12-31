from fractions import Fraction as F

def bounds(n):
    lo,hi=0,10**14
    while hi-lo>1:
        m=(lo+hi)//2
        z=F(m,10**14)
        if n*z+3*(n-1)*z*z<1:lo=m
        else:hi=m
    a,b=F(lo,10**14),F(hi,10**14)
    return (3*n*a*(1-a)**(n-1)/(1+3*a),
            3*n*b*(1-a)**(n-1)/(1+3*a))

def exp_bound(x):
    y=t=F(1)
    for i in range(1,17):
        t*=x/i
        y+=t
    assert 0<x<1
    return y,y+t*x/17*2

for n in range(2,150):
    lower,upper=bounds(n)
    if n==45:
        assert upper<exp_bound(F(2*n*1000,1910361))[0]
        assert lower>exp_bound(F(2*n*1000,1910362))[1]
    else:
        assert upper<exp_bound(F(2*n*10,19104))[0]
assert 3*F(149,150)**149<1+F(300,1911)
print('unique first length 45, lifetime/slot in (1910.361,1910.362)')
print('other lengths 2..149 excluded through 1910.4; tail from 150')
