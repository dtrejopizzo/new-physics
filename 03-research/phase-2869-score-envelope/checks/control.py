from fractions import Fraction as F
def envelope(j,d,t):
 j=min(j,d)
 if not j:return F(0)
 a=max(j,2*j/d-1)
 return j/((1-t)*(1+t*a))
for l in range(1,21):
 for k in range(1,l+1):
  j,d=F(k,20),F(l,20)
  a=max(j,2*j/d-1)
  m=j/(1+a)
  p=[m,1-m-m/a,m/a]
  x=[-1,0,a]
  assert min(p)>=0 and sum(p)==1
  assert sum(u*v for u,v in zip(p,x))==0 and 2*m<=d
  for i in range(10):
   t=F(i,10)
   J=sum(u*v*v/(1+t*v) for u,v in zip(p,x))
   assert J==envelope(j,d,t)<=d/(1-t*t)
print('commuting checks',2100)
g=F('.288')
R=F('.35')
J=F('.0125')
for j,d in [(J,F(1)),(F('.015'),F('.018'))]:
 if d<1:g=F(".315")
 a=F('.8')-g
 price=max(a*a*envelope(j,d,R*a),g*g*envelope(j,d,F('.64')+R*g))
 risk=1/(100000*price+(F(22,7)/R)**2)
 print(j,d,'risk lower billionths',int(risk*10**9))
 assert risk>F(".002021337")
assert F('.035025')**2/F('.060690')>F('.0202')
