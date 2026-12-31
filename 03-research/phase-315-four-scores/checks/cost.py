from fractions import Fraction as F
E=((0,0,0),(1,0,0),(0,1,0),(0,0,1))
def expand(S):
 return {(x+i,y+j,z+k) for x,y,z in S for i,j,k in E}
def down(U):
 return all((x-i,y-j,z-k) in U for x,y,z in U for i,j,k in E if x>=i and y>=j and z>=k)
D={frozenset(E[:1])}
for n in range(1,13):
 if n==10:print([sorted(S) for S in D if len(expand(S))==20])
 assert min(len(expand(S)) for S in D)==[4,7,9,10,13,15,16,18,19,20,23,25][n-1]
 if n==10:assert [S for S in D if len(expand(S))==20]==[expand(E)]
 print(n,len(D),min(len(expand(S)) for S in D))
 D={S|{v} for S in D for v in expand(S)-S if down(S|{v})}
S=frozenset([(0,0,0)])
W={S};todo=[S]
while todo:
 U=todo.pop()
 E={(z,x,y) for a,b,c in U for x,y,z in [(a,b,c),(a+1,b,c),(a,b+1,c),(a,b,c+1)]}
 for j in (0,1):
  V=frozenset((z%3,x,y) for z,x,y in E if z//3==j)
  if V and V not in W:
   W.add(V);todo.append(V)
print(len(W),max(map(len,W)))
assert len(W)==33 and max(map(len,W))==57
A=F(65,66);B=F(67,840)
amin=A*(1-F(8,300))*7/44
amax=A*50/314
bmin=B*(F(1,3)-F(48,5000))*7/44
bmax=B*50/942
assert amin>F(152,1000) and amax<F(157,1000)
def grid(a,b):
 for i in range(20):yield a+(b-a)*i/20,a+(b-a)*(i+1)/20
bounds=[]
for a,A1 in grid(amin,amax):
 for b,B1 in grid(F(97,100)*bmin,bmax):
  lo=a+b; hi=A1+B1; u=a*b; v=A1*B1
  X=(144*lo-256*v)/(81-72*lo+64*v),(144*hi-256*u)/(81-72*hi+64*u)
  Y=(64*lo-256*v)/(9+32*hi-64*u),(64*hi-256*u)/(9+32*lo-64*v)
  Z=(16*lo+256*u)/(1+8*hi+64*v),(16*hi+256*v)/(1+8*lo+64*u)
  bounds.extend([(Y[0]+X[0])/(Z[1]+X[1]),(Y[1]+X[1])/(Z[0]+X[0])])
print('ratio in millionths',int(min(bounds)*10**6),1+int(max(bounds)*10**6))
assert min(bounds)>F(2,3) and max(bounds)<F(7,10)
assert all(not(min(bounds)<=F(i,j)<=max(bounds)) for j in range(2,12,2) for i in range(j+1))
