from fractions import Fraction as F
D=F(14,10**6)+8*F(1,10)*F(1,10000)
P=12*D/(F(1,4)-D)
def bound(i,j):
    u=F(i,1000)
    e=F(j,1000)
    s=(1-e-F(1,1000))*u
    blo=F(1,2)+(1-e-F(1,1000))*(1-u-F(1,1000))/2
    bhi=F(1,2)+(1-e)*(1-u)/2
    d=s**4/(64*bhi**2)
    x=blo*blo/2+d
    y=bhi*bhi/2-d
    return (F(99,100)**4*x*x/(x+F(1,25))-P)/(y+P)
m=min(bound(i,j) for i in range(950,1000) for j in range(100))
assert m>F(112,100)
print("5000 boxes",m)
assert (32*F(22,7))**2<63*13**2*(1-F(1,2**64))
assert F(13,4*32500)==F(1,10000)
assert F(32500*2,1)/F(4,100)==1625000
for i in (950,975,1000):
    for j in (0,50,100):
        u,e=F(i,1000),F(j,1000)
        b=1-((1-e)*u+e)/2
        for sign in (-1,1):
            from math import comb
            v=sum(comb(4,k)*(1+sign*F((-1)**k,2))*(1-e/2-u*(1-e))**k*(1-e/2)**(4-k)/16 for k in range(5))
            assert v==b**4+sign*(u*(1-e))**4/32
print('18 refill identities and simultaneous budgets OK')
