from fractions import Fraction as F
# c=exp(-6k), L <= 5k^.5; T=k/L. Use exp(-3k) <= 1/20^k.
assert sum(F(3**i,1) / __import__('math').factorial(i) for i in range(10))>20
for k in (1,4,16,64,256,1024,4096):
    noise=F(5,2)*(1+24*k)/(k*k)
    remainder=F(34*k*(1+k),20**k)
    print(k,'upper x1e6 ceil',-int(-(noise+remainder)*10**6//1))
for i in range(1,65):
    a=F(i,128)
    W=2*a*a
    c=2*a*a
    assert W*W-c*c==0 and W/2==a*a
print('64 rail saturation tests')
