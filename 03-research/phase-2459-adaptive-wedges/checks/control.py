from fractions import Fraction as F
for i in range(1,50):
 s=F(i,100)
 h=min(8*s+1,6*s+F(3,2))
 assert 4*s/h==max(4*s/(8*s+1),4*s/(6*s+F(3,2)))
 assert (h==8*s+1)==(s<=F(1,4))
for m in range(2,202,2):
 for i in range(1,65):
  d=F(1,64*i*m)
  w2=min(d,F(1,64*m*m))
  assert d*d<=w2<=d and m*m*w2<=F(1,64)
  assert d**4/w2==max(d**3,64*m*m*d**4)
assert F(1,4)*F(1,4)==F(1,16) and F(2,15)*F(1,4)==F(1,30)
print('49 power choices, 6400 occupation controls, example verified')
