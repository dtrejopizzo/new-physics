from fractions import Fraction as F
from itertools import product
R=F(9,100)
K=(1+R*R)/(1-R*R)
constant=6*(4+2*K)/(1-R*R)
assert constant<37
print("constant", -(-constant*10**6//1))
count=0
for p in product(range(9),repeat=4):
 if sum(p)!=8:continue
 a,b,c,d=[F(i,8) for i in p]
 l=[a+b-c-d,a-b+c-d,a-b-c+d]
 s,t,u=sorted(map(abs,l),reverse=True)
 i,j,k=sorted(range(3),key=lambda h:abs(l[h]),reverse=True)
 for v in [(1,0,1),(0,1,-1),(2,-3,5)]:
  assert sum((1-l[h]**2)*v[h]**2 for h in range(3)) >= (1-t*t)*(v[j]**2+v[k]**2)
  def channel(v):
   return (s*v[0],t*v[1],u*v[2])
  def turn(v):
   return (-v[1],v[0],v[2])
  v1=channel(v)
  v2=turn(turn(turn(channel(turn(v)))))
  assert [(v1[h]+v2[h])/2 for h in range(2)]==[(s+t)*v[h]/2 for h in range(2)]
 count+=1
print("Pauli channels",count)
for n in range(1,13):
 static=sum((-1)**(b*n) for b in (0,1))
 iid=sum((-1)**sum(bits) for bits in product((0,1),repeat=n))
 learned=sum((-1)**(b*n+b*n) for b in (0,1))
 assert iid==0 and learned==2 and static==2*(n%2==0)
 print(n,static//2,iid,learned//2)
