from fractions import Fraction as F
from itertools import product
count=0
for h,g,j,l in product(range(7),repeat=4):
    k,t=h+j,g+l
    assert 2*max(k,t)>=j+l
    for r,c in ((h+g,3*(h+g)),(max(2*k,k+g),2*k+h+3*g),(2*max(k,t),2*k+h+2*t+g)):
        assert c<=3*r
        assert c*2-3*r<=4*r
        count+=1
print("rail costs",count)
count=0
for i,j in product(range(25),range(61)):
    x,y=F(i,120),F(j,120)
    for a in map(lambda v:F(v,60),range(1,31)):
        goal=2*a/5
        if 5*x/2+y<=F(1,2) and 2*x+y<=F(2,5):
            assert F(1,2)-3*x/2-(1-a)*y>=goal
            assert F(2,5)-x-(1-a)*y>=goal
        else:
            assert x+a*y>=goal
        count+=1
print("allocation",count)
