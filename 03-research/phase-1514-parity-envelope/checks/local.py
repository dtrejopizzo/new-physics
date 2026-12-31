from fractions import Fraction as F
x=F(32,5)
a=s=F(1)
for k in range(1,41):
    a*=x/k
    s+=a
u=s+a*x/41/(1-x/42)
lo=1/(1+F(100000,28)/s)
known=F(4,25)+F(9,25)*112*u/100000
assert lo>F(144,1000)
assert known<F(404,1000)
assert known<F(636,1000)**2 and u/100000<F(78,1000)**2
assert F(714,1000)**2<F(51,100)
print('disk risk at 100000: lower > .144, known upper < .404, calibrated upper < .51')
