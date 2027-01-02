from fractions import Fraction as F
d=128
q=F(1,2*d)
a=F(4,5)
assert q*q/2==F(1,8*d*d)
for i in range(d):
    for j in range(d):
        assert ((i+j)-(j+i))%d==0
        assert ((i-j)%d==0)==(i==j)
for T in (25000,50000):
    l=1/(1+T*q*a*a)
    print(T,l,'ratio upper',F(468,100000)/l)
    assert F(468,100000)/l<F(59,100)
