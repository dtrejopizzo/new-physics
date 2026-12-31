from fractions import Fraction as F
# G0-I/4 on the symmetric edge direction and the remaining axis
det=F(3,2)*F(3,4)-2*F(3,8)**2
assert det>0
for i in range(101):
 c=F(i,100)
 d=(1-c)/8
 assert (1-c)/8>=d/2 and (1-c)/8>=c*d/2
assert 2*F(7,48)==F(7,24)
assert F(512,3)*F(5,4)==F(640,3)
assert 32*F(75,4)+F(5,4)*1600==2600
assert F(5,4)*F(640,3)==F(800,3)
print('determinant',det,'slack grid',101,'noise',2600,'bias multiplier',64+F(800,3))
