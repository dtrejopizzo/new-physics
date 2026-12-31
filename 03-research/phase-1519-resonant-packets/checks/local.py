from fractions import Fraction as F
def exp(x):
    s=a=F(1)
    for j in range(1,31):
        a*=x/j
        s+=a
    return s,s+a*x/31/(1-x/32)
k=24
assert F(7,16)*(k/(k-F(1,10)))**2<F(5,9)
assert 2*(14+F(9,4)*16)**2<=71**2
assert F(4,60)<F(26,100)**2
L=300000
assert 4/(1-F(4000,L**2))<F(401,100)
h=F(8000,L**2)+F(40,k*L)
e=F(14,10000)
assert 2*((30+71*F(26,100))*F(401,100)/L+7*h)<e
v=1-(F(22,7)/17)**2/2
hi=(F(112,100000)+(F(64,10)*e)**2)*exp(F(192,100))[1]/v**2
info=(1+1/(1-F(25,56)**2))/28
lo=4/(24+100000*info*(1/exp(F(16,5))[0]+4*e**2))
print('millionths: timing lower',int(lo*10**6),'resonant upper',int(hi*10**6)+1)
assert hi<F(86,10000) and lo>F(113,10000)
