from fractions import Fraction as F
h=F(662607015,10**42)
kB=F(1380649,10**29)
theta=F(3,10)
Wmax=h/(2*F(314,100)*3000*kB*theta)
assert Wmax<F(85,10**16)
assert 1000/(2*F(22,7)*Wmax)>18*10**15
print('W upper attoseconds',-(-Wmax*10**18//1))
print('pole lower THz',(1000/(2*F(22,7)*Wmax))//10**12)
p=F(86,10000)+F(1,200000)
n=10000
bad=2*((1+p)**40/2)**250
lam=F(45,1000)
m=F(707,1000)*F(96,100)**2*F(95,100)
gap=m-F(55,100)-F(1,100)/(1-2*lam)
assert gap>lam
def expupper(x):
    s=t=F(1)
    for j in range(1,60):
        t*=x/j
        s+=t
    return 1/s
def root(x):
    from math import isqrt
    return F(isqrt(x*10**32//1)+1,10**16)
miss=(root(bad)+root(expupper(n*lam*lam/2)))**2
print('good strings mean lower millionths',m*10**6//1)
print('miss upper billionths',-(-miss*10**9//1))
assert miss<F(41,10**6)
