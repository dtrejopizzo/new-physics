from fractions import Fraction as F
# Represent u2,u3 by p +/- sqrt(3) h
for i in range(-10,11):
 for j in range(-10,11):
    x,y=F(i,10),F(j,10)
    p,h=-x/2,y/2
    assert (x*x+2*(p*p+3*h*h))/3==(x*x+y*y)/2
    assert F(2,3)*(x*x-p*p-3*h*h)==(x*x-y*y)/2
    assert 4*p*h==-x*y
    r=x*x+y*y
    s=(F(4,3)+8*r)/64
    m=(F(5,8)-F(2,3)+2*r)/64
    assert (s/4-m)*F(512,3)==1
v=F(15,1440)
bias=max(1-36*F(81,100)**2*3/128,F(36*5,128)-1)
risk=bias**2+F(36**2,90)*F(4,3)*(v*(F(14,48)+F(1,1536))+20*v*v)
print('grid',441,'shots',90*1080,'risk',risk,float(risk))
assert risk<F(3,10)
