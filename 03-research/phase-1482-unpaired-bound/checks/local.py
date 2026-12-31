from fractions import Fraction as F
k=F(25,199)
def A(s):return (9*s*s-1)/(4*(1+k*(3*s-1)/2))
def B(s):return (1-s*s)/(4*(1-k*(1+s)/2))
def C(s):return s*(1-s)/(1-k*s)
def f(x):return x*(x-F(1,2))/(1-k+2*k*x)
lo,hi=F(45,100),F(48,100)
assert A(lo)<B(lo) and A(hi)>B(hi)
assert lo*(1-lo)>F(1,4)*(1-lo*lo)/(1-k*(1+hi)/2)
for _ in range(40):
    m=(lo+hi)/2
    if A(m)>B(m):hi=m
    else:lo=m
print('endpoint outward millionths',lo*10**6//1,-(-hi*10**6//1))
for s in [lo,hi,F(2,5),F(1,2)]:
    assert 4*f((1+3*s)/4)==A(s)
    assert -4*f((1-s)/4)==B(s)
    assert -4*f((1-s)/2)==C(s)
assert lo**2>F(1,5)
print('strict extension beyond paired certificate')
t=F(1,10)
assert F(199,1)/(1+(1-k)**2*t*t/(1-k*k*t*t))==F(1319825,6683)
print('equal distance',t/2,'passive limit',199,'other upper',F(1319825,6683))

