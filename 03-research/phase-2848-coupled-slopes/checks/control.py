from fractions import Fraction as F
from math import comb
from functools import lru_cache
class I:
 def __init__(s,l,r=None):
  s.l,s.r=(l.l,l.r) if isinstance(l,I) else (F(l),F(l if r is None else r))
 def __add__(s,t):
  t=I(t);return I(s.l+t.l,s.r+t.r)
 __radd__=__add__
 def __mul__(s,t):
  t=I(t);a=[x*y for x in (s.l,s.r) for y in (t.l,t.r)]
  return I(min(a),max(a))
 __rmul__=__mul__
 def mag(s):return max(abs(s.l),abs(s.r))
def sym(x):return I(-x,x)
n,m=45000,45000
P,Q,b,L,q=map(F,['.060690','.060214','.035025','.8','.46'])
var=P-(b*L)**2
adj=var-2*q*b*L*(1-P)+q*q*P*(1-P)
VN=10**6*(P/n+adj/m)
VW=10**6*var/(m*L*L)
low=10**6*(Q-F('.0354')**2-F('.00735')**2)/(m*L*L)
C=10**6*(F('.0147')*(F('.071')+q)+F('.000252')*(1+q))/(2*m*L)
# one pilot centered summand, both coordinates
M=F('.036')
V=F('.00005')
K={2:V}
for j in range(3,9):
 K[j]=V*M**(j-2)+sum(comb(j-1,l-1)*K[l]*V*M**(j-l-2) for l in range(2,j-1))
def cumul(i,j):
 if i+j>2:return sym(m*K[i+j])
 return [I(low,VW),sym(C),I(2,VN)][i]
@lru_cache(None)
def moment(i,j):
 if i+j<2:return I(int(i+j==0))
 return sum((comb(i-int(i>0),s-int(i>0))*comb(j-int(i==0),t-int(i==0))*cumul(s,t)*moment(i-s,j-t)
             for s in range(int(i>0),i+1) for t in range(int(i==0),j+1) if s+t>=2),I(0))
def prod(A,B,i):
 return sum(x*y*moment(i,j+l) for j,x in enumerate(A) for l,y in enumerate(B))
def bound(t):
 a,h,j,k=map(F,['28.18','-.155','-.124','.00845'])
 G=[a+t*(h+t*(j+t*k)),h+t*(2*j+3*k*t),j+3*k*t,k]
 B=F('.03513')+t*F(1,1000)
 H=[B*x for x in G]
 H[0]=H[0]+(-1)
 main=prod(G,G,2).r+700*prod(G,H,1).mag()+350**2*prod(H,H,0).r
 e=F('.058')
 return main+e**2*prod(G,G,0).r+2*e*(prod(G,G,1).mag()+350*prod(G,H,0).mag())
assert 1000*(1+q+F('.071')+q*P)/m<M
assert 1000*(1+F('.071'))/(m*L)<M
assert max(P*(1+q*q),P/(L*L))*10**6/m**2<V
g=F('.000365')
survival=F('.99999')
trace=F('.063')
assert trace*(1-trace/2)>F('.060504')/survival
assert F('.251')**2>trace and F('.355')**2>2*trace
assert F('1.00001')**2*survival>1
h=F('.000184')
assert g*(2*F('.251')+g)<h
s=F('.000130')
assert g*F('1.00001')*(F('.355')+g*F('1.00001')/2)<s
mass=s+2*trace*h
assert 2*L*mass<F('.000252') and 500*q*F('.000252')<F('.058')
assert F('.03513')-L*s>b
a=F('.044008')+s
assert a*L<F('.0354') and 2*a*F('.16')+2*h<F('.0147')
assert F('.060504')+h<P and F('.060400')-h>Q
assert F('.044008')*F('.51')+h<F('.023')
assert 10**6*((Q-F('.023')**2)/n+(Q-F('.0354')**2-F('.00735')**2-2*q*F('.0354')+q*q*Q*(1-P))/m)>2
assert 1000*(a-F('.03513'))<F('9.01')
def cover(l,r):
 global count
 count+=1
 u=bound(I(l,r))
 if r-l<=F(1,80) and u<F('2028'):return u
 assert r-l>F(1,5000),(l,r,int(u*1000))
 mid=(l+r)/2
 return max(cover(l,mid),cover(mid,r))
count=0
cuts=[F('-.105')]+list(map(F,range(10)))+[F('9.01')]
for l,r in zip(cuts,cuts[1:]):
 print(l,r,int(cover(l,r)*1000)+1)
print('nodes',count)
assert 1-F('.002021337')/F('.002147799')>F('.0588')
assert F('5.32')+F('1.265')*(30*7+30+F('1.5')*28)<365
def estimate(total,plus,minus,plus_hits,minus_hits):
 A=F(plus+minus,m)-q*F(plus_hits-minus_hits,m)
 t=1000*(F(plus-minus,m)/L-F('.03513'))
 gain=F('28.18')+t*(F('-.155')+t*(F('-.124')+F('.00845')*t))
 return max(-F('.35'),min(F('.35'),gain*(F(total,n)-A)))
assert estimate(0,650,-650,1410,1410)==0
assert estimate(350,650,-650,1410,1400)==-estimate(-350,650,-650,1400,1410)
assert estimate(n,650,-650,1410,1410)==F('.35')
