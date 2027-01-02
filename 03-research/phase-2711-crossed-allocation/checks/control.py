from fractions import Fraction as F
from math import comb,prod
n=25000
q=F(".912")**2*F(".012")
mu=n*q
z=mu*F(".04")**2
def parts(k,m=1):
    if not k:
        yield []
    for i in range(m,k+1):
        for a in parts(k-i,i):
            yield [i]+a
from math import factorial as fac
def moment(k):
    p=[F(0)]*(k//2+1)
    for a in parts(k):
        j=len(a)
        h=sum(i%2 for i in a)//2
        count=fac(k)//(prod(fac(i) for i in a)*prod(fac(a.count(i)) for i in set(a)))
        p[h]+=count*prod(n-i for i in range(j))*q**j*F(".04")**(2*h)*F(comb(2*h,h),4**h)/mu**(k//2)
    return p
P=[moment(k) for k in (0,2,4,6,8)]
def diff(k):
    return [sum((-1)**j*comb(k,j)*sum(P[k-j])*P[j][i] for j in range(i,k+1)) for i in range(k+1)]
p2,p4=diff(2),diff(4)
assert min(p2)>=0 and p2[0]>F("4.86") and min(p4)>=0 and sum(p4)<277
assert F("4.86")**3>277*F(".64")**2
a=F(".05")
assert z<F(".4") and q*F(".04")**2<F(".00002")
gain=(a*(F(".64")-F(".2")-F(".00002")*F("2.8"))-a*a*F("3.8"))/(1-a*a)
assert gain>F(".012")
D=2+z-q*F(".04")**2
k=z*z/(D*D)
fixed=F(".01")*(1-k)
adapt=fixed-F(".01")*k*k*F(".012")/(z*z)
print("fixed floor and adaptive upper in trillionths",int(fixed*10**12),int(adapt*10**12)+1)
print("improvement lower in trillionths",int((fixed-adapt)*10**12))
assert fixed>F(".009723101") and adapt<F(".009722524") and fixed-adapt>F(".000000577")
