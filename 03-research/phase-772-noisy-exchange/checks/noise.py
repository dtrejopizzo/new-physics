from fractions import Fraction as F
a=F('.96')
assert 1-2*F('.1')**2-2*F('.01')>=a
eps=F('.000146')*F('1.21')+F('.000008')*(12+F(22,7)/750)+F('.000702')**2
e=2*eps/(1-eps)
p=F('.09')*(1-eps)
floor=F('.89')
assert (1-a+e)/2<F('.021')
assert F('1.038')**200<2**11
assert 20000*p*(1-F('1.021')/F('1.038'))>28
def v(n):return 1/(n*p)+3/(n*p)**2
V,W=v(30000),v(20000)
assert W*(2-a*a)>V*a*a
risk=((V+W)*(2-a*a+4*e)+8*e*e)/floor**2+4*F(1,2**28)+16*F(1,2**100)
for x in (eps,e,V,W,risk):print(x*10**9//1+1)
assert risk<F('.00128')
