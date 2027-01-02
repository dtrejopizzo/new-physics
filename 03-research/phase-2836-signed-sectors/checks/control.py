from fractions import Fraction as F
from math import isqrt
g=F('.03441')
def root(z):
 return F(isqrt(int(z*10**12))+1,10**6)
def bound(a,b,c,d,l,r):
 # occupations [a,b],[c,d], normalized determinant [l,r]
 q=max(u+v-2*u*v for u in (a,b) for v in (c,d))
 e=q*g*r/4
 vac=(1-b)*(1-d)
 even=g*(b/(1-b)+d/(1-d))/(1-e/vac)
 if a*c: even+=min(1,g*((1-a)/a+(1-c)/c)/(1-e/(a*c))) if a*c>e else 1
 else: even+=1
 if e*even<limit:return True
 B=c*(1-d)
 if not B:return False
 # Q^2-4AB=(a-b)^2 for exact occupations
 y=root(g/B)
 if c>b:y=min(y,root(g*(1-l)/B)*q/(c-b))
 loss=1 if c<=b else min(1,(1-l)*q*q/(c-b)**2)
 vnum=min(g*(b/(1-b)+d/(1-d)),2*g*loss*(b/(1-b)+d/(1-d)))
 for j in range(20):
  s=F(j,20)
  if a*c and s*s>g*min(1,2*loss)*((1-a)/a+(1-c)/c):continue
  E=min(e,b*d*(1-s))
  if not E:continue
  upper=s+F(1,20)
  pos=upper
  if a*c>E:pos=min(pos,upper**2/(1-E/(a*c)))
  odd=(1-d)*max(0,s-y)**2
  if E*(pos+vnum/(1-E/vac)-odd)>=limit:return False
 return True
limit=F('.0046')
count=0
def visit(a,b,c,d,l,r,depth):
 global count
 if a>d:return
 count+=1
 if bound(a,b,c,d,l,r):return
 assert depth<30,(a,b,c,d,l,r)
 i=max(range(3),key=lambda i:((b-a)*8,d-c,(r-l)/3)[i])
 args=[a,b,c,d,l,r]
 for k in (0,1):
  child=args[:]
  child[2*i+k]=(args[2*i]+args[2*i+1])/2
  visit(*child,depth+1)
visit(F(0),F('.8'),F(0),F('.8'),F(0),F(1),0)
print('boxes',count,'ceiling',g+limit+F('.000189'))
assert F('.0319524')>F('.81')*(g+limit+F('.000189'))
a,b,u,e=map(F,['.01','.7','.005','.0035'])
assert (F('.8')-a-u)*(F('.8')-b)>e and (a-u)*b==e
q=a+b-2*a*b
base=u*u/(a*(1-a))+4*e/q
actual=4*e/(q+2*e)
for p,s,sign in [(a*b,b*u,-1),((1-a)*(1-b),-(1-b)*u,-1),
                 (a*(1-b),(1-b)*u,1),((1-a)*b,-b*u,1)]:
 actual+=s*s/(p+sign*e)
assert base<g and actual-base>F('.001')
print('comparison',base,actual)
