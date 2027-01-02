from fractions import Fraction as F
grid=[F(i,32) for i in range(33)]
count=0
for t in grid[:14]:
 a,b=(1-t*t)/(1+t*t),2*t/(1+t*t)
 assert a>=b and a*a+b*b==1
 for x in grid:
  A=x*a*a+(1-x)*b*b
  c=(2*x-1)*a*b
  assert c*c<=A*(1-A) and abs(c)<=a*b
  for u in grid:
   z=a*b*u
   n=1+2*a*b*(1-u)
   assert n>=2*z
   # Original Gram determinant in branch-adapted coordinates
   assert (a*a*u)*(1-u+b*b*u)-(a*a*u*(1-u))==z*z
   assert z*(n-z)-z*(n-2*z)==z*z
   count+=1
def power(d):
 return min(F(1,14),max(F(1,16),F(1,12)-d/6))
assert power(F(1,12))-power(F(1,6))==F(1,144)
print(count,'filter and Gram checks, exponent gap 1/144')
