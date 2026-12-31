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
print([a for a in P if sum(shadow(a))==30])
from collections import Counter
def grow1(x):return grow([x])
def parts(U):
 ids={v:1<<i for i,v in enumerate(sorted(grow(U)))}
 w=[sum(ids[y] for y in grow1(x)) for x in sorted(U)]
 def rec(i,l,r,a,b):
  if l>15 or r>15 or bin(a).count("1")>32 or bin(b).count("1")>32:return
  if i==30:
   yield (bin(a).count("1"),bin(b).count("1"))
   return
  yield from rec(i+1,l+1,r,a|w[i],b)
  yield from rec(i+1,l,r+1,a,b|w[i])
 yield from rec(1,1,0,w[0],0)
A=[s for s in C(pts(3),16) if len(grow(s))==30]
print(len(A))
print(Counter(parts(grow(A[0]))))
assert {frozenset(s) for s in A}=={frozenset(x for x in pts(3) if x[i]+x[j]) for i,j in C(range(4),2)}
mins=[0,4,7,9,10,13,15,16,18,19,20,23,25,26,28,29,30]
for n in range(2,17):
 assert all(mins[i]+mins[n-i]>=mins[n] for i in range(1,n))
print("disconnected minimum lower bound",min(mins[i]+mins[16-i] for i in range(1,16)))
