from fractions import Fraction as F
for i in range(17):
 t=F(i,16)
 assert t*t/2+t*(1-t)+(1+(1-t)**2)/2==1
 for x in range(16):
  n=bin(x).count('1')
  for a in range(4):
   for b in range(a):
    mask=(1<<a)|(1<<b)
    p=0
    for y in range(16):
     if y&~x or y&mask!=mask: continue
     k=bin(y).count('1')
     p+=t**k*(1-t)**(n-k)
    assert p==(t*t if x&mask==mask else 0)
print('1632 inclusive thinning checks and 17 normalizations')
