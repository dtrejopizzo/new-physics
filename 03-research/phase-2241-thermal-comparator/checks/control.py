from fractions import Fraction as F
from math import factorial
# RT2240H lower bound rounded down. Check its replay separately.
lower=F(2511336,1000)
m=384000
d=F(1,10**36)+F(1,4)**64
e=m*d/(1-d)
z=F(1,10**15)
assert e<z*z and 400000*d/(1-d)<z*z
assert 400*29+F(29**3,2)+2*F(22,7)*69*29<37000
exp21=sum(F(21**k,factorial(k)) for k in range(81))
fail=m/exp21
L=(1-fail)*lower
risk=fail+F(124422,10**6)+e
def ceil(x):
    return -(-x.numerator//x.denominator)
print('preparation failure ceiling ppb',ceil(fail*10**9))
print('quarter-turn failure ceiling ppb',ceil(risk*10**9))
print('efficient information floor in thousandths',int(L*1000))
assert risk<F(1,8) and L>2500
for n,root in ((86400,F(46476,1000)),(100000,F(50))):
    assert root**2>=F(n,40)
    upper=(root+10*n*z)**2
    print(n,'comparator ceiling millionths',ceil(upper*10**6),
          'ratio floor millionths',int(L/upper*10**6))
    assert upper<L
