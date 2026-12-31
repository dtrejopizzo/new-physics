from fractions import Fraction as F
def exp(x):
    assert 0<=x<=4
    s=a=F(1)
    for k in range(1,31):
        a*=x/k
        s+=a
    return s,s+a*x/31/(1-x/32)
m,d=F(48,100),F(272,100)
N=100000
lo=1/(1+N/(28*exp(m+d)[0]))
bias=exp(d*(exp(m/64)[1]-1))[1]-1
hi=112*exp(2*m)[1]/N+bias*bias
assert lo>F(682,100000)
assert hi<F(336,100000)
assert 2*hi<lo
print('millionths: unmarked lower',int(lo*10**6),'marked upper',1+int(hi*10**6))
tail=F(1)
for j in range(1,17):
    tail*=d/j
tail/=exp(d)[0]*(1-d/17)
err=exp(m)[1]*(d*F(22,7)/4096+2*tail)
finite=112*exp(2*m)[1]/N+(bias+err)**2
assert finite<F(36,10000)
print('12-bit finite register upper millionths',1+int(finite*10**6))
