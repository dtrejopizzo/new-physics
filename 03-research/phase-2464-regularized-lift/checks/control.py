from fractions import Fraction as F
for i in range(1,50):
 s=F(i,100)
 p=max(4*s+F(3,2),2*s+2)
 assert 2-p<=-2*s and F(3,2)-p<=-4*s
 assert (p==2*s+2)==(s<=F(1,4))
for l in range(2,52):
 for j in range(1,11):
  e=F(1,j*l)
  d=e+F(1,l)
  assert min(e,l*e*e)*d<=2*e*e
  for a in range(6):
   for b in range(6):
    # H=yy* + diag(1,0)
    A,B,C=a*a+1+d,a*b,b*b+d
    det=A*C-B*B
    x,y=(C*a-B*b)/det,(A*b-B*a)/det
    V=x*a+y*b
    assert A*x+B*y==a and B*x+C*y==b
    assert d*(x*x+y*y)<=V<=1
print('49 exponent, 500 balance and 18000 inverse checks')
