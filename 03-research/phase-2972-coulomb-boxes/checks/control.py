from fractions import Fraction as Q
pi=Q(22,7)
v=6*Q(1,100)*(Q(1,12)-1/(2*pi**2))
r=Q(7,40)
assert r*r>Q(3,100)
b=Q(67,1000)
assert b*b>v/(1-r)**4
gap=3*3**2*100//10-2
mean=v*Q(3,100)/(1-r)
err=2*b/gap+pi*(mean+b*b/gap)
assert err<Q(8,10000)
assert err+Q(1,5000)<Q(1,1000)
print('mean error <=',mean,'gap >=',gap,'full error <=',err)
print('reserved drift 1/5000, total < 1/1000')
