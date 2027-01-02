from fractions import Fraction as F
from math import comb, factorial
for eta in (F(99,100),F(6,7),F(85,100)):
    for n in range(6,13):
        weight=comb(n,6)*(1-eta)**(n-6)
        assert weight*eta**6==sum(eta**6*(1-eta)**(n-6) for k in range(1<<n) if bin(k).count("1")==6)
        if eta>=F(6,7):
            assert weight<=1
        elif n==7:
            assert weight>1
s=F(99,100)**6
p=F(1167,10000)
assert F(124,1000)*s>p
k=1210
m=p*11800
assert (m-k)**2/(2*m)>10
assert sum(F(10**j,factorial(j)) for j in range(24))>20000
l=F(175,136)
t=F(42,100)
v=(F(100,288)+F(400,128))/(k*l*l)
b=F(6,100)*(F(131,10000)+F(5,175))+F(5,2)*(F(918,10**6)+F(1,10000)/(F(124,1000)*l))
assert b<F(637,100000)
root=F(2867,100000)
assert ((1-t*F(180,175))*F(4,100))**2+t*t*v<root**2
risk=((root+t*b)**2+F(8,20000)*F(4,100)**2)/(1-F(12,100)**2)
assert risk<F(1,1000)
score=s*F(3,8)*(F(85,100)*F(999,1000)**11*F(59,100)-F(15,10**6)-F(5,24)*((1+F(61,100)**2)/2+F(5,10000)))-F(24,100000)
assert score>F(12,100)
print("risk upper",risk,"score lower",score)
