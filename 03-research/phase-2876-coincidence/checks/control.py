from fractions import Fraction as F
n=0
for i in range(-5,6):
 for j in range(-5,6):
  for k in range(1,6):
   p=[F(i+j*t-k*t*t,100) for t in (-1,0,1)]
   assert p[0]-2*p[1]+p[2]==-F(k,50)
   assert max(map(abs,p))>=F(k,200)
   n+=1
print('quadratic controls',n)
