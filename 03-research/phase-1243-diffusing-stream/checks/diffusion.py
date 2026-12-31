from fractions import Fraction as F
from math import factorial
N=100000
x=F(3,100)**2/2
assert 2400*F(3,100)-N*F(4,5)*x/(1-x)>35
exp=sum(F(35)**j/factorial(j) for j in range(90))
err=8*2*317/exp
assert err<F(4,10**12)
low,high=F(17593367,10**12),F(17594339,10**12)
target=F(176,10**7)
L=(N+1)*(F(80000,12)-1)
U=(N+1)*(F(80000,12)+1)
for a,b in ((F(8,10**18),0),(F(1,10**17),0),(0,F(55,10**15)),(0,F(67,10**15))):
    upper=high+a*U+b*N+err
    lower=low+(1-(a*N**3+b*N)/4)*F(9999,10000)*(a*L+b*N)-err
    assert upper<target or lower>target
    print(a,b,'risk in trillionths',int(lower*10**12),int(upper*10**12)+1)
