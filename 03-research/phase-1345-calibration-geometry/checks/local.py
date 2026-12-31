from fractions import Fraction as F
r=F(1,16)
h=F(1,32)
assert F(1,3)-2*r*F(3,2)>F(1,8)
for x,y in [(1,0),(F(3,5),F(4,5)),(0,-1)]:
    assert x*x+y*y==1
    for j in range(1,33):
        u=F(j,64)
        a=F(1,32)
        b=a*(1+u)
        assert (a*r*(1+u)*x,a*r*(1+u)*y)==(b*r*x,b*r*y)
        assert b*b-a*a<=3*u*a*a
        assert F(1,3)+2*(h*h+(r*(1+u))**2)>F(1,3)+2*(h*h+r*r)
for t in (2,4,16,32):
    n=t**4
    for e in (F(1,t),F(1,t*t),F(1,t**3)):
        print(n,e,'relative magnitude risk scale',1+t*t*e)
