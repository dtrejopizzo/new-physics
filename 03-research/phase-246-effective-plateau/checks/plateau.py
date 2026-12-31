from fractions import Fraction as F
C,Q=F('.6495'),F('.7072')
assert C*C < F(27,64) and Q*Q > F(1,2)
v=F('.01')
delta=v*(Q-C)/(1-v)
gap=2*(C-delta-F(5,8))
r=F('.0173')
assert delta*(F(1,2)+delta) < r*r
assert gap>2*(v/2+r)
print('strict unused-label slack at 1 percent')
v=F('.6884')
t=F(3,20)
c=(1-t*t)/(1+t*t)
s=2*t/(1+t*t)
a=(2+v)/3
b=2*(1-v)/3
assert c*c+s*s==1
assert F('1.414214')**2 > 2
L=(1+c)*(a+b*s/F('1.414214'))
assert L*L>F(27,8)
print('rotated square beats classical at visibility 0.6884')
