from functools import lru_cache
from itertools import combinations
def normalize(S):
 x=min(S)
 return tuple(sorted((a-x[0],b-x[1]) for a,b in S))
def children(S,d):
 U=sorted({(x+i,y+j) for x,y in S for i,j in [(0,0),(1,0),(0,1)]})
 for n in range(max(1,len(U)-d),min(d,len(U))+1):
  for C in combinations(U[1:],n-1):
   L={U[0],*C}
   yield normalize(L),normalize(set(U)-L) if len(L)<len(U) else ()
@lru_cache(None)
def works(S,d,h):
 if not S or not h:return True
 return any(works(a,d,h-1) and works(b,d,h-1) for a,b in children(S,d))
for d in range(1,5):
 for h in range(1,5):
  if not works(((0,0),),d,h):
   print(d,'fails at',h)
   break
 else: print(d,'survives through',h)
for radius in (1,2,3):
 P=list(__import__('itertools').product(range(radius+1),repeat=2))
 W={normalize(S) for i in range(1,5) for S in combinations(P,i)}
 while True:
  V={S:next(((a,b) for a,b in children(S,4) if a in W and (not b or b in W)),None) for S in W}
  U={S for S in W if V[S]}
  if U==W:break
  W=U
 print(radius,len(W))
 if W:
  todo=[((0,0),)]
  seen=set()
  while todo:
   S=todo.pop()
   if not S or S in seen:continue
   seen.add(S)
   print(S,V[S])
   todo.extend(V[S])
  break
assert [next(h for h in range(1,5) if not works(((0,0),),d,h)) for d in (1,2,3)]==[1,2,4]
assert ((0,0),) in W and len(seen)==10
