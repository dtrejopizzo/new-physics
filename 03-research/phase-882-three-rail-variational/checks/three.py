from fractions import Fraction as F
v=F(11,100)
k=F(1,2)+1/(4*v)
def bound(z):
    return (F(3,8)-z/2)*(F(1,8)-4*k*z*z)/(k/8+F(1,16)-k*z)
def feasible(s,z):
    a=F(3,8)-z/2-k*s*s
    b=F(1,8)-4*k*z*z
    c=s*(F(1,4)-2*k*z)
    assert a*b-c*c==(k/8+F(1,16)-k*z)*(bound(z)-s*s)
    return -F(1,4)<=z<=F(1,4) and s*s<=F(1,4)+z and min(a,b,a*b-c*c)>=0
# Positive denominator and outward rational subdivision of the determinant bound
assert k/8+F(1,16)-k*F(11,100)>0
assert 4*k*F(11,100)**2>F(1,8)
best=max((bound(F(i,10000)),F(i,10000)) for i in range(-1100,1101))
print('sample',best)
for i in range(-1100,1100):
    x,y=F(i,10000),F(i+1,10000)
    near=min(abs(x),abs(y))
    upper=(F(3,8)-x/2)*max(0,F(1,8)-4*k*near**2)/(k/8+F(1,16)-k*y)
    if not i+1100: high=upper
    high=max(high,upper)
print('upper squared millionths',(high*10**6).__ceil__())
assert feasible(F(3574,10000),best[1])
assert high<F(3576,10000)**2
assert bound(0)<F(3574,10000)**2
assert v/(1+4*v)<F(28,100)**2
