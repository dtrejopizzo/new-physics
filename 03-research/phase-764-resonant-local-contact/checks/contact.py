from fractions import Fraction as F
p=F(22,7)
# c^2=8(2-sqrt(2))/pi^2
assert F('1.415')**2>2
c=F('.68')
assert 8*(2-F('1.415'))>c*c*p*p
s=F('.734')
assert c*c+s*s>1
A=p/(2*c)
D=F(1200)
off=s*(4*A+3*A*A)/D
err=off+F('.002')
miss=(err+F('.00252'))**2
N=50000
m=N*(1-F('.89')**6)*(1-miss)
risk=2*(1/m+3/m**2+F('1e-10')+(F('.003080')+2*miss)**2)
for x in [A,off,err,miss,risk]:
    print(x*10**9//1+1)
assert err<F('.02') and risk<F('.000110') and m>25000
