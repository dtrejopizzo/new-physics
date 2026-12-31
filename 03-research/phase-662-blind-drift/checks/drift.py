from fractions import Fraction as F
g=F(1,5)
p=F(2,3)
n=833
r=(15/p+3/(1-p))/(4*g*g*n)
assert r<F('.237')
assert 15*n*F(198605,25000)<100000
assert F(21,100)*F(4,5)==F(24,100)*F(7,10)
assert (F(4,5)-F(7,10))**2/16==F(1,1600)
print('shots',15*n,'risk <=',r,'source-aware floor',F(1,1600))
assert F('.224')*F('.75')==F('.21')*F('.8')
assert F('.912')**2<4*F('.21')<4*F('.224')<(F('.96')*F('.999'))**2
print('physical floor',(F('.8')-F('.75'))**2/16)
