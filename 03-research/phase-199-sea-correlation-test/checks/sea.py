from fractions import Fraction as F
pi=F(22,7)
D=20
eta=F(99,100)
dist=pi**3/320+2*F(1,9*D)
lower=eta**2*F(707,1000)*(1-2*dist)
cut=F(52,100)
assert F(707,1000)**2<F(1,2)
print('mean lower millionths',lower*10**6//1)
assert lower>F(54,100)
n=50000
x=n*(cut-F(1,2))**2/2
s=t=F(1)
for i in range(1,50):
    t*=x/i
    s+=t
print('each tail upper billionths',-(-10**9//s))
assert s>20000
