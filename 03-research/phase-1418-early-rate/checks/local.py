from fractions import Fraction as F
lo,hi=F(89,100),F(91,100)
atom=((1-hi)/2)**4/8
gamma=F(98505,100000)
ratio=(1+lo)/(1-lo)
diff=atom**2*(ratio**2-1)/2
assert atom*F(9801,20000)>F(1,10**7)
assert gamma*F(17,10)*diff/16>F(1,10**13)
assert hi*(1-3*lo/4+hi**2/4)/4<F(1,8)
# log via atanh on rational arguments
def ln(x):
 z=(x-1)/(x+1)
 a=sum(2*z**(2*j+1)/(2*j+1) for j in range(80))
 return a,a+2*z**161/(161*(1-z*z))
def log2(x):
 a,b=ln(x)
 c,d=ln(F(2))
 return a/d,b/c
def H(p,j):
 return p*log2(1/p)[j]+(1-p)*log2(1/(1-p))[j]
def show(lower,upper):
 print(lower*10**6//1,-(-upper*10**6//1))
show(H(F(3,8),0)-F(2,3)*H(F(3,4),1),1-F(2,3)*H(F(3,4),0))
from itertools import product
for t,b,c,x,(a,h) in product((lo,hi),((lo**2-3*hi/4+F(1,4))/4,(hi**2-3*lo/4+F(1,4))/4),(-hi*(1-3*lo/4+hi**2/4)/4,-lo*(1-3*hi/4+lo**2/4)/4),(-F(4,5),F(7,10)),((F(1,2),1),(F(1,4),-1))):
 den=a+h*c*x
 num=h*b-t**3*a*x
 assert den>0 and -4*den<=5*num and 10*num<=7*den,(a,h,x,num,den)
print('cone OK')
t=F(9,10)
b=(t*t-3*t/4+F(1,4))/4
c=-t*(1-3*t/4+t*t/4)/4
def entropy(x,upper):
 rows=[(F(1),F(x))]
 for _ in range(12):
  rows=[(p/2+h*c*y,h*b*p-t**3*y/2) for p,y in rows for h in (1,-1)]
 assert sum(p for p,y in rows)==1
 total=0
 for p,y in rows:
  z=(2*c*y/p)**2
  assert z<=F(1,16)
  cost=p*sum(z**j/(2*j*(2*j-1)) for j in range(1,6))
  total+=cost*10**16//1
 cost=F(total,10**16)
 if not upper:cost+=F(len(rows),10**16)+F(1,16)**6*F(16,15)/132
 return 1-cost/ln(F(2))[upper]
show(entropy(1,False)-F(2,3)*H(F(3,4),1),entropy(0,True)-F(2,3)*H(F(3,4),0))
