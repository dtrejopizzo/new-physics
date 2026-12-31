from fractions import Fraction as F
from math import factorial
e=F(3,10**15)
assert 3*(F('6.3')/500)**8<e
delta=F(1,10**7)
g=F(9,10**8)
assert delta-e>g and g*sum(F(17**i,factorial(i)) for i in range(60))>1
assert 46**2*(1-e)**2>2000 and 46*(1802000+4)<10**8
assert 210000**3*g>8*10**8
assert 10**16/g<(4*10**11)**2
assert 4*10**11+210000**3//2<5*10**15
q=F(2,3)*(F('6.3')/900)**2
assert 35*q**4<F(1,10**16)
# compressed error <= 2 failure + 2 e/(1-e) plus cross bounds
assert e/(1-e)<F(4,10**15)
assert 4*F(4,10**15)*F(1,10**16)<F(2,10**15)**2
err=F(2,10**14)
loss=1-(1-delta-err)**2
assert 9*loss/(1-loss)+2*err/(1-delta)<F('.00000181')
assert 4*err*100000*F('.16')<F(2,10**9)
def tail(x):
    return 1/sum(x**i/factorial(i) for i in range(51))
def cosine(x,n):
    return sum((-x*x)**i/factorial(2*i) for i in range(n+1))
# cos(action/2) = 7/13
lo,hi=F('2.004'),F('2.005')
assert cosine(lo/2,7)>F(7,13)>cosine(hi/2,8)
eps=F('.0003')
assert F('.0012')/4==eps
assert F('.069')**2/16<eps
tau=F('.000239')+F('.56')*eps
v=F('.0003')
bias=(F('.005795')+F('1.6')*F('.000015')+F("6.4")*F(".00000181")+F('3.2')*tau*F('.049'))**2
risk=(bias+4*(F('2.055')+F('5.2')*(tau+F('.00000181')))*F(49001,49000)/51000+4*v*tail(F(80)))/(1-2*tail(F('.1')**2/(2*v)))
print('upper in 1e-9 rad^2',-(-risk*10**9//1))
assert risk<F('.000196800')
