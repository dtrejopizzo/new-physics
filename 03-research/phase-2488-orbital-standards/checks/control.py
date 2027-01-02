from fractions import Fraction as F
for l in range(2,1001):
    assert min(2*l-1,(l-1)*(l-2)+2)>=l
for n in range(1,32):
    r=F(n,32)
    for eta in (1,1-r):
        pre=(1-r)/eta
        assert 0<=pre<=1 and pre*eta==1-r
for j in range(1,101):
    # h/D=2^(-l), round the 3l/4 exponent upward, r=1/2.
    D=2**j
    cost=sum((D>>l)*2**(1+(3*l+3)//4) for l in range(j+1))
    assert cost<=32*D
s=F(1,4)
assert 1/max(2*s+2,4*s+F(3,2))==F(2,5)
print('999 slot checks, 62 serial losses, 100 budget checks and endpoint passed')
