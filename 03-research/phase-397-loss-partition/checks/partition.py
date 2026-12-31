from fractions import Fraction as F
u=F('.96')
f=F('.0001')
x,y=F('.0004'),F('.0008')
a,b=u/(1-x),u/(1-y)
assert F('.955')<a<b<1
L=1-u
p,q=(a-u)/L,(b-u)/L
# D = L (sqrt(q(1-p))-sqrt(p(1-q)))^2
def floorroot(t):
    from math import isqrt
    return F(isqrt(t.numerator*10**24//t.denominator),10**12)
D=L*(p+q-2*p*q-2*floorroot(p*q*(1-p)*(1-q)))
T=1+2*F('.0814')**2+F('.46')**2
det=F('.46')-F('.0814')**2
C=(D*T+4*(a-b)**2*det)/208
for N in [1414,100000]:
    tv=floorroot(N*C)+F(1,10**12)
    mse=((1-f)*(y-x))**2*(1-tv)/4
    print('copies',N,'TV upper millionths',-(-tv*10**6//1),'RMSE lower millionths',int(floorroot(mse)*10**6))
    assert tv<F('.21')
print('necessary copies for 95 percent',-(-F('.81')//C))
