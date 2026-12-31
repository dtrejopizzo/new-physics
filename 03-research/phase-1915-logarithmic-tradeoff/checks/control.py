from fractions import Fraction as F
q,a=F(1,10000),F(1,400)
assert a*(100+F(1,100))<1
for n in (4,9,16,25):
    Z=sum(q**j for j in range(2*n+1))
    cost=a*a*(q**(2*n-1)+q**(2*n))/Z
    assert cost<=2*a*a*q**(2*n-1)
    for t in (F(1,4*n),F(1,2*n)):
        g=0
        for j in range(2*n):
            last,g=g,1/(t+g)
        assert t/(t+g/n)>=F(1,2) and t/(t+last/n)<=F(1,5)
    assert (F(3,80)-8*q/(1-q)-4*n*q**(n+1)/(1-q))/Z>=F(1,32)
    print(n,'cost below 10^-',4*(2*n-1)+4,'gain at least',a/(32*n))
