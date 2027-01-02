from fractions import Fraction as F
for j in range(-100,101):
    t=F(j,10)
    x,y=(1-t*t)/(1+t*t),2*t/(1+t*t)
    assert (x*x+y*y)/2+((1-y)**2+x*x+(-1-y)**2+x*x)/8==1
    assert 1-(x*x-y*y)==2*y*y
assert (1-F(2,10)-F(1,20)-F(1,400))/4>F(18,100)
for j in range(101):
    a=F(j,280)
    assert (F(1,16)+a/4>=F(1,14))==(j>=10)
print("201 normalization and Gram tests, margin and 101 threshold checks passed")
