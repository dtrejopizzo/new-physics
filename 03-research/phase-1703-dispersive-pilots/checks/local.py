from fractions import Fraction as F
l=F(3,4)
a=F(1,2)
def check(s):
    lam=(1+l)*(1-s)/(2*(1-2*s)**2)
    m=(1+l)**2*(1-s)**2/(4*(1-2*s)**2)
    b=a*m/l
    assert l<=lam<=1 and b<=F(2,3)
    assert 4*(1-s)*l>=1+l
    for j in (1,2):
        high=b*(l**j+l)/(1+l)
        low=a*lam**j*((1-s) if j==1 else (1-2*s)**2)
        assert low==high
    for z in (a,b,a*(1-s),a*(1-2*s)**2,F(0),F(2,3)):
        c=F(1,2)-(F(3,4)-z)/(2*(1-z)**2)
        assert 0<=c<=F(1,2)
    return m
for i in range(201):
    check(F(i,10000))
m=check(F(1,100))
k=2/(m+l)
bias=(m-l)/(m+l)
risk=4*(F(64,9*40000)+bias**2+F(16,9)*k*k*((1+l)**2/38000+F(1,22000)))
print('201 phase bounds; maximum, floor, risk upper',m,((m-l)/(2*m))**2,risk)
print('ceiling millionths',-(-risk*10**6//1))
assert 4*risk>F(1,64)
risk-=4*k*k*((1+l)**2*(a*l*F(99,100))**2/38000+(a*l*l*F(98,100)**2)**2/22000)
print("variance-refined upper",risk,"ceiling millionths",-(-risk*10**6//1))
assert 4*risk<F(1,64)
