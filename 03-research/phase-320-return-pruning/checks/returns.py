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
from itertools import combinations_with_replacement as comb
from collections import Counter
def valid(p):
 t=sum(map(m,p))
 if t%16:return False
 k=t//16
 if k<3:return False
 u=list(map(shadow,p))
 for n in range(max(map(sum,u)),33):
  if sum(map(m,u))<=n*(k+1)<=sum(m(x)+(len(x)-1)*(n-sum(x)) for x in u):return True
 return False
Q=[p for p in comb(P,4) if valid(p)]
print(Counter(sum(map(m,p))//16 for p in Q))
for k in (4,5):
 print(Counter(min(a[0] for a in p) for p in Q if sum(map(m,p))==16*k))
def slices(k,a):
 def rec(i,S,room):
  if i<0:
   yield S
   return
  layer=[x for x in pts(k) if x[0]==i]
  for V in C(layer,a[i]):
   T=S+V
   if len(grow(T))+sum(shadow(a)[:i])<=32:
    yield from rec(i-1,T,room)
 yield from rec(len(a)-1,(),32)
from itertools import permutations
from operator import itemgetter
orders=[itemgetter(*p) for p in permutations(range(4))]
def orbit(S):
 return {frozenset(map(o,S)) for o in orders}
def canonical(S):return min(tuple(sorted(s)) for s in orbit(S))
A=set()
for k in (3,4,5):
 for a in sorted({p[0] for p in Q if sum(map(m,p))==16*k}):
  for S in slices(k,a):
   if not any(map(min,zip(*S))):A.add(canonical(S))
print(sorted(Counter((sum(s[0]),len(grow(s))) for s in A).items()))
from functools import lru_cache
def norm(S):
 m=tuple(map(min,zip(*S)))
 return frozenset(tuple(x-y for x,y in zip(p,m)) for p in S)
def shift(S,b):
 return frozenset(tuple(x+y for x,y in zip(p,b)) for p in S)
@lru_cache(None)
def placements(k):
 return [(t,shift(V,b)) for t in allA for V in allA[t] for b in pts(k-sum(t[0]))]
@lru_cache(None)
def options(s):
 U=grow(s)
 return [(t,norm(U-R)) for t,R in placements(sum(s[0])+1) if R<=U and len(grow(U-R))<=32]
allA={s:orbit(s) for s in A}
while True:
 B={s for s in A if len(grow(s))==30 or any(t in A and (len(r)<16 or canonical(r) in A) for t,r in options(s))}
 print(len(B),Counter((sum(s[0]),len(grow(s))) for s in B),flush=True)
 if A==B:break
 A=B
small={canonical(s) for s in C(pts(3),15) if len(grow(s))<=30}
allA={s:orbit(s) for s in A}
placements.cache_clear()
options.cache_clear()
import ctypes as ct,subprocess,tempfile
code=r"""
#include <stdint.h>
static uint64_t w[32];
static int n,count;
static unsigned out[100000];
static void dfs(int i,int l,int r,uint64_t a,uint64_t b,unsigned mask){
 if(l>15||r>n-15||__builtin_popcountll(a)>32||__builtin_popcountll(b)>32)return;
 if(i==n){if(count<100000)out[count]=mask;count++;return;}
 dfs(i+1,l+1,r,a|w[i],b,mask|(1u<<i));
 dfs(i+1,l,r+1,a,b|w[i],mask);
}
int run(int k,uint64_t *p){
 n=k;count=0;
 for(int i=0;i<n;i++)w[i]=p[i];
 if(k==30)dfs(1,1,0,w[0],0,1);else dfs(0,0,0,0,0,0);
 return count;
}
unsigned getmask(int i){return out[i];}
"""
with tempfile.TemporaryDirectory() as d:
 subprocess.run(['cc','-std=c11','-O3','-shared','-fPIC','-x','c','-','-o',d+'/lib.so'],input=code,text=True,check=True)
 lib=ct.CDLL(d+'/lib.so')
@lru_cache(None)
def splits(s):
 u=sorted(grow(s))
 assert len(u) in (29,30)
 idx={x:1<<j for j,x in enumerate(sorted(grow(u)))}
 assert len(idx)<=64
 w=(ct.c_uint64*len(u))(*(sum(idx[t] for t in grow([x])) for x in u))
 n=lib.run(len(u),w)
 assert 0<=n<=100000
 result=set()
 for i in range(n):
  mask=lib.getmask(i)
  l={x for j,x in enumerate(u) if mask>>j&1}
  result.add((canon(norm(l)),canon(norm(set(u)-l))))
 return sorted(result)
@lru_cache(None)
def canon(s):return canonical(s)
@lru_cache(None)
def high(s):
 return [(t,canon(r)) for t,r in options(s) if len(t)==16 and len(r)<=16]
@lru_cache(None)
def viable(s,h):
 if len(s)==16:return s in A
 if len(s)<15 and len(grow(s))<=28:return True
 if len(s)==15 and len(grow(s))<=30:return s in small
 if not h:return True
 return feasible(s,h-1)
def feasible(s,h):
 if any(t in A and viable(r,h) for t,r in high(s)):return True
 return len(grow(s))<=30 and any(viable(t,h) and viable(r,h) for t,r in splits(s))
for h in range(1,3):
 while True:
  viable.cache_clear()
  B={s for s in A if feasible(s,h)}
  D={s for s in small if feasible(s,h)}
  print(h,len(B),len(D),flush=True)
  if A==B and small==D:break
  A,small=B,D
print([(sum(s[0]),len(grow(s))) for s in A])
assert not A and not small
