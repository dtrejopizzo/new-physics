from fractions import Fraction as F
def exp(x):
    s=a=F(1)
    for j in range(1,31):
        a*=x/j
        s+=a
    return s,s+a*x/31/(1-x/32)
assert 15*4*F(22,7)<190 and 15*4*F(22,7)**2<600
assert 40+2*7*190+190**2+1200<41000
eps=F(102500,10**10)
delta=F(16,5)*eps
v=1-(F(22,7)/17)**2/2
N=100000
hi=((112+625*delta)/N+(50*delta)**2)*exp(F(192,100))[1]/v**2
L=(1+1/(1-F(25,56)**2))/28
lo=4/(24+N*L*(1/exp(F(16,5))[0]+4*eps**2))
print('millionths: timing lower',int(lo*10**6),'one pointer upper',int(hi*10**6)+1)
assert hi<F(81,10000) and lo>F(113,10000)
