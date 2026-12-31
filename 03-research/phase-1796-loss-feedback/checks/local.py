from fractions import Fraction as F
from math import factorial
M,d=160,8
N=(M-1)*d
A=F(N,100)
B=(F(d*(M*M-1),3)-N)/10000
pi2=F(22,7)**2
delta=F(65882,10**9)
def upper(x):
    return -(-x*10**9//1)
for p in (F(1),F(4,5),F(0)):
    c=min(1,1/(2*p)) if p else 0
    left=p*(A+B*p)*c*c
    right=left+(A+B)*(1-2*p*c)
    assert right>=left and (c==0 or left==right)
    noise=pi2*right/(2*M*M)
    hold=F(1,10000) if p else 0
    err=1-(1-pi2/(2*M*M))*(F(9938,10000)-delta)+noise+hold
    mu=50000*(1-F(999,1000)*F(9995,10000)*F(999,1000)*(1-noise)*(1-hold))
    print('efficiency',p,'gain',c,'phase error, recovery, mean mistakes (billionths)',*map(upper,(noise,err,mu)))
    if p:
        assert mu<251 and err<F(1,100)
        z=(251-mu)**2/(251+mu)
        fail=1/sum(z**i/factorial(i) for i in range(24))
        assert fail<F(1,100)
        print('honest rejection upper in billionths',upper(fail))
    else:
        assert err>F(1,100)
# Early loss, no correction, incident contrast .9995, T/T2=.001.
from math import comb
fourth=sum(w*comb(N,k)*factorial(k)*F(1,100)**k for k,w in enumerate([0,1,7,6,1]) if k)
drop=F(314,100)**2*(A+B)/(2*M*M)-pi2**2*fourth/(24*M**4)
lower=50000*(1-F(999,1000)*F(9995,10000)*F(1000,1001)*(1-drop))
assert lower>250
reject=1-lower/(lower-250)**2
print('no feedback mean and rejection lower in billionths',int(lower*10**9),int(reject*10**9))
assert reject>F(1,10)
