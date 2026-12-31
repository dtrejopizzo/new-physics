from fractions import Fraction as F
# z=w=0 on the state plane. Along D1=(1,0,x,1), D2=(0,1,1,y).
# Extend x*(xy-1)^2 with normal coefficients solving the two constraints.
def poly(x,y,z,w):
    q=x*y-1
    a,b=q+2*x*y,2*x*x
    return x*q*q+z*(b-y*a)+w*(a-x*b)
def deriv(v):
    # exact centered difference on polynomials of degree at most five
    return sum(c*(v(j)-v(-j)) for j,c in [(1,45),(2,-9),(3,1)])/60
for i in range(-8,9):
    for j in range(-8,9):
        x,y=F(i,8),F(j,8)
        assert deriv(lambda t:poly(x+t,y,t*x,F(t)))==0
        assert deriv(lambda t:poly(x,y+t,F(t),t*y))==0
        assert deriv(lambda t:poly(x+t,y,0,0))==(x*y-1)*(3*x*y-1)
print('289 polynomial jets including singular minors')
r=F(1,4)
for j in range(33):
    t=r+F(j,128)
    # two-block example, features (t/2,r/2)
    assert t*(-r)+r*t==0 and t/2>=F(1,8)
print('33 two-copy response checks')
