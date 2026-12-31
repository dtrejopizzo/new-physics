from fractions import Fraction as F
e=F(1,10**6)
assert 72*e*e<1
assert 3*(1-(18*e)**2)>(F(8,5)+18*e)**2
assert 108*F(3,2)/F(4,5)**2<16**2
assert 2*16**2<18**2*(1+F(99,100))
assert 1-(16*e)**2>F(99,100)**2
assert 108+6<130 and 6*130==780
assert 780<1800*(F(4,9)-780*e)
assert (1560+9*1800)*e<F(2,100)
a=F(8,27)
assert 1-(18*e)**2>F(999,1000)**2
assert 5*(F(999,1000)*a-F(2,100))>F(10,9)+F(2,100)
assert F(3,2)*(F(12,100)+90*e)<F(181,1000)
assert 1-F(181,1000)**2>F(98,100)**2
assert (a*F(98,100)-F(4,100))*F(3,2)>F(37,100)
assert F(10,9)*F(37,100)>F(12,100)
margin=F(8,3)*F(37,100)**2-180*e-F(12,100)
assert margin>0
for i in range(101):
 l=F(i,300)
 assert (1-l)*F(4,9)+4*l*F(1,9)==F(4,9)
 assert -(1-l)*F(2,3)+4*l*F(1,9)==-F(2,3)+F(10,9)*l
 assert (1-l)*F(2,3)+4*l*F(1,3)==F(2,3)*(1+l)
 assert (1-l)*F(4,9)+4*l*F(4,9)==F(4,9)+4*l/3
print('cosine radius',e,'ratio grid',101,'UU margin',margin)
