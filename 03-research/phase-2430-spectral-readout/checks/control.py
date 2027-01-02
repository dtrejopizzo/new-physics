from fractions import Fraction as F
diag_product=F(1,4)-F(1,6)
assert diag_product==F(1,12)
assert 4*diag_product==F(1,3)
assert (1-(F(22,7)/40)**2/2)/3>F(33,100)
for j in range(-100,101):
    u=F(j,10)
    x,y=(1-u*u)/(1+u*u),2*u/(1+u*u)
    assert x*x+y*y==1
    assert (x-1)*(x+1)+y*y==0
    assert -F(2,3)*(y*(x+1)-(x-1)*y)/4==-y/3
    assert F(2,3)*((x-1)**2+(x+1)**2+2*y*y)/4==F(2,3)
print("Projector, overlap, contrast and 201 rational phase tests passed")
