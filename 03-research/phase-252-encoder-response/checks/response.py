from fractions import Fraction as F
a=F(3,5)
b=F(3,10)
w=1-b
B=a*a-b*b
p=(B*B-w*w*b*b)/(B*(B+w*w))
assert 0<p<b/(a+b)
plus=(1-p+a*p/b)/2
minus=1-p-plus
assert min(p,plus,minus)>0
assert -a*p+b*(plus-minus)==0
assert B*B*(1-p)==w*w*(b*b+B*p)
assert F(1,4)<F(27,64)
print('optimal populations',p,plus,minus)
print('mean zero and exact stationary equation passed')
