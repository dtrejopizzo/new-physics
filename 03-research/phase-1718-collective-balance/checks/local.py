from fractions import Fraction as F
a=F(244697,434560)+F(3605473,4432512)
b=F(81,6208)-F(1,388)
l,h=F(1414,1000),F(1415,1000)
assert l*l<2<h*h and b>0
assert F(4,3)<F(139,100)<a+b*l<a+b*h<F(140,100)
print('trace enclosure',a+b*l,a+b*h)
for k in range(1,101):
    n,s=k**3,k**2
    assert 2*(F(s,n)+F(4,s)+F(24*n,s*s))<=F(58,k)
print('rate majorant checked k=1..100')
