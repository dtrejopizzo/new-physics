from fractions import Fraction as F
def exp(x):
    a=s=F(1)
    for k in range(1,31):
        a*=x/k
        s+=a
    return s,s+a*x/31/(1-x/32)
S=(1+exp(F(2,5))[1])/exp(F(32,5))[0]
risk=4/(24+400000*S/31)
assert risk>F(5,100)
assert F(335,10000)**2>F(112,100000)
for d,target in [(2000,47),(5000,35)]:
    h=F(48,d)
    rms=F(335,10000)*exp(F(8,5))[1]+2*h*exp(h)[1]
    assert rms*rms<F(target,1000)
    print('width 1/',d,'static lower (millionths)',int(10**6*risk),'switched upper (millionths)',1+int(10**6*rms*rms))
