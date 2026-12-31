from fractions import Fraction as F
from math import lcm
def lists(t,maxk):
 b=(t*t-3*t/4+F(1,4))/4
 c=-t*(1-3*t/4+t*t/4)/4
 mats=[(4*a/3,4*h*b/3,4*h*c/3,-4*a*t**3/3) for a,h in ((F(1,2),1),(F(1,4),-1))]
 den=lcm(*(x.denominator for m in mats for x in m))
 mats=[tuple(int(x*den) for x in m) for m in mats]
 rows=[(5,0,0,5)]
 for k in range(1,maxk+1):
  rows=[(a*p+c*q,b*p+d*q,a*r+c*s,b*r+d*s) for p,q,r,s in rows for a,b,c,d in mats]
  total=5*den**k
  masses=[]
  for sign in (-1,1):
   w=sorted(((p*5+sign*4*r)//5 for p,q,r,s in rows),reverse=True)
   assert min(w)>0 and sum(w)==total
   masses.append(w)
  yield k,total,masses
def bound(k,total,ms,D,rate):
 costs=[]
 for m in range(k+1):
  mass=1-max(F(sum(w[:2**m]),total) for w in ms)
  pin=2*mass**2*F(9,25)**k
  hell=2*mass**2/(F(7,3)**k+F(19,9)**k)
  costs.append(max(pin,hell))
 best=(F(0),0,0)
 for i in range(k):
  for j in range(i+1,k+1):
   slope=(costs[i]-costs[j])/(j-i)
   base=costs[i]+slope*i
   if all(base-slope*m<=z for m,z in enumerate(costs)):
    best=max(best,((base-slope*(k+D)*rate)/(k+slope*(k+D)),i,j))
 return best
for k,total,ms in lists(F(9,10),16):
 delta,i,j=bound(k,total,ms,12,F(456300,10**6))
 if delta:print(k,i,j,int(delta*10**16))
from itertools import product
lo,hi=F(89,100),F(91,100)
for t,b,c,x,(a,h) in product((lo,hi),((lo**2-3*hi/4+F(1,4))/4,(hi**2-3*lo/4+F(1,4))/4),(-hi*(1-3*lo/4+hi**2/4)/4,-lo*(1-3*hi/4+lo**2/4)/4),(-F(4,5),F(7,10)),((F(1,2),1),(F(1,2),-1),(F(1,4),-1))):
 den=a+h*c*x
 num=h*b-t**3*a*x
 assert 4*den/3>=F(1,5) and -4*den<=5*num and 10*num<=7*den
print('joint cone OK')
weights=sorted([2**bin(i).count('1') for i in range(8192)],reverse=True)
delta,i,j=bound(13,3**13,[weights],12,F(459148,10**6))
print('iid',i,j,int(delta*10**16))
