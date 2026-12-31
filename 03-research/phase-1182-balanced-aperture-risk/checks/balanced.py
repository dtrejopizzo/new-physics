from fractions import Fraction as F
N=100000
n=N//2
P=F(1,4)
eta=P*F(1999,2000)
g=F(1499,1500)
assert n*(1-g)**2 <= (1+g)**2
scale=N*P/4
err=scale*4*N*F(12,4**48)
assert err<F(1,10**18)
root=F(11179,100)
assert root**2>n*eta+1
hi=scale*2/g**2*(1/((n+1)*eta)-2/((n*eta+1)*root)+12/((n+1)*(n+2)*eta**2))+err
def lower(d,R,m):
    q=R**2/(m+2)
    s=2*q*R**2/(m+3)
    prior=4*m*(m+1)/(R**2*(m-1))+6+9*q/4
    return (1-q/4)**2/(1-d/(1+R)+s/(4*(1-R))+prior/(N*P))-err
fixed=lower(F(1,36*5),F(1,2),14)
local=lower(F(1,2),F(1,4),4)
for key,x in [('feedback upper',hi),('fixed lower',fixed),('local lower',local)]:
    print(key,'ppm interval',int(x*10**6),int(x*10**6)+1)
assert fixed>hi and 3*hi<2*local
