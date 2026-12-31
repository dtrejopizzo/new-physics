from math import isqrt
f=[0]+[n+1+(isqrt(8*n-1)+1)//2 for n in range(1,17)]
def gen(n,c,last=0):
 if n==0:
  if last<=c:yield ()
  return
 for i in range(1,n+1):
  cost=max(f[i],last)
  if cost>c:continue
  for r in gen(n-i,c-cost,i):yield (i,)+r
def shadow(a):return tuple(max(f[x],y) for x,y in zip(a+(0,),(0,)+a))
from itertools import product
for n in (10,13,14,15,16):
 A=set(gen(n,2*n))
 print(n,len(A),min(sum(shadow(a)) for a in A))
 def ok(a):
  u=shadow(a)
  if sum(u)<2*n:return True
  for b in product(*(range(x+1) for x in u)):
   if tuple(filter(bool,b)) in A and tuple(x-y for x,y in zip(u,b) if x>y) in A:return True
  return False
 while A:
  B={a for a in A if ok(a)}
  print(len(B))
  if A==B:break
  A=B
 if n==14:print(sorted(A))
 if n==14:
  from itertools import combinations_with_replacement as comb
  def m(a):return sum(i*x for i,x in enumerate(a))
  def valid(a):
   k=sum(map(m,a))
   return k%14==0 and k>=42 and sum(m(shadow(x)) for x in a)==2*k+28
  C={a for a in comb(sorted(A),4) if valid(a)}
  assert not C
  print("joint profiles",len(C))
for d in range(2,26,2):
 assert all(not 689976*d<=1000000*j<=698212*d for j in range(d+1))
print("collision-free through 25")
