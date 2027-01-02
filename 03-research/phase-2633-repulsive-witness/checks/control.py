from fractions import Fraction as F
from math import factorial
def exp_upper(x):
    return 1/sum(x**j/factorial(j) for j in range(80))
eta=F(97,100)
p=F(99,100)
lam=p*p+(1-p)**2
V=eta**2*lam
# each coordinate error .08; sin(.13) >= .13-.13^3/6
e=F(8,100)
a=F(13,100)
assert 2*e*e < V*V*(a-a**3/6)**2
assert F(707,1000)**2<F(1,2)
mean=V*(1-a*a/2)*F(12,13)*F(707,1000)
threshold=F(55,100)
assert mean>threshold
train=16*exp_upper(4000*e*e/2)
false=exp_upper(16000*(threshold-F(1,2))**2/2)
miss=exp_upper(16000*(mean-threshold)**2/2)
assert (8*4000+16000)*2==96000
print('mean floor ppm',int(10**6*mean))
print('false alarm ppb ceiling',int(10**9*false)+1)
print('joint failure ppb ceiling',int(10**9*(train+miss))+1)
# interference transfer at u=0, pi/2, pi
for z in [(1,0),(0,-1),(-1,0)]:
    x,y=z
    re=(p*p*(1-x)+(1-p)**2*(x*x-y*y-x))/2
    im=(-p*p*y+(1-p)**2*(2*x*y-y))/2
    print('transfer',re,im)
assert re==lam and im==0
