from fractions import Fraction as F
a,b=F(3,4),F(1,4)
for k in range(1,1001):
    assert F(1,k)<=F(1,k+1)+F(3,(k+1)*(k+2))
for i in range(1,101):
    eps=F(i,100000)
    for f in (eps/18,2*eps):
        q=(b-f)/(1-f)
        assert (1-f)*q*(1-q)/(a*b)==q/b
    r=F(i,1000)
    for j in range(-100,101):
        x=F(j,100)
        assert 3*r*r/16-3*x*x/8+F(27,4)*(x/3-r/6)**2==3*(x-r)**2/8
assert F(4,3)+F(3,16)*F(8,9)==F(3,2)
print('1000 count inequalities, 200 frame factors and 20100 radial cancellations OK')
