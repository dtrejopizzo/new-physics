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
def m(a):return sum(i*x for i,x in enumerate(a))
for n in (15,16):
 P=list(gen(n,2*n))
 for a in P:
  for i in range(1,len(a)):
   assert sum(shadow(a[:i]+(0,)+a[i:]))>2*n
 print(n,len(P),min(sum(shadow(a)) for a in P),max(map(m,P)))
 if n==15:assert [a for a in P if m(a)==15]==[(5,6,3,1)]
from itertools import combinations as C
def pts(k):return [a for a in product(range(k+1),repeat=4) if sum(a)==k]
def grow(S):return {x[:i]+(x[i]+1,)+x[i+1:] for x in S for i in range(4)}
def pool():
 for S in C(pts(3),15):
  U=grow(S)
  if len(U)<=30:yield S
 T=pts(4)
 L=[[x for x in T if x[i]==3] for i in range(4)]
 B=[x for x in T if max(x)<3]
 for V in C(B,11):
  if any(sum(x[i]==2 for x in V)!=3 for i in range(4)):continue
  for W in product(*L):
   S=V+W
   if all(sum(x[i]==0 for x in S)==5 for i in range(4)) and len(grow(S))<=30:yield S
from collections import Counter
A=list(pool())
print(Counter((sum(s[0]),len(grow(s))) for s in A))
while A:
 def ok(s):
  U=grow(s)
  for i in range(4):
   for R in candidates[i]:
    if R<=U and len(grow(U-R))<=30:return True
  return False
 candidates=[[{x[:i]+(x[i]+1,)+x[i+1:] for x in t} for t in A] for i in range(4)]
 A1=[s for s in A if ok(s)]
 print(len(A1))
 if len(A1)==len(A):break
 A=A1
from functools import lru_cache
def norm(S):
 m=tuple(map(min,zip(*S)))
 return frozenset(tuple(x-y for x,y in zip(p,m)) for p in S)
@lru_cache(None)
def test(s,h):
 U=grow(s)
 if len(U)>30:return False
 if len(U)<=28 or h==0:return True
 for t in A:
  for b in pts(sum(next(iter(U)))-3):
   R={tuple(x+y for x,y in zip(p,b)) for p in t}
   if R<=U and test(norm(R),h-1) and test(norm(U-R),h-1):return True
 return False
assert len(A)==24
assert not any(test(frozenset(s),2) for s in A)
print("no survivor with two further splits")
for S in C(pts(3),16):
 if len(grow(S))==30:
  print("sixteen, shadow thirty, omitted",sorted(set(pts(3))-set(S)))
  break
else:raise AssertionError
