# Checks

Read after the [design](../DESIGN.md). Exact arithmetic and checks of the witness follow below.
```python
from fractions import Fraction as F
from itertools import product
L,b,H,m,c,d=[F(x,10**6) for x in [291280,13956,291068,11985,13956,11985]]
def vec(i):
 t=F(i,1000)
 return 2*t/(1+t*t),(1-t*t)/(1+t*t)
h,z=vec(86)
x,y=vec(42)
p=x/(h+x)
q=(1-p-p*z/y)/2
s=1-p-q
assert min(p,q,s)>0 and -p*h+(q+s)*x==p*z+(q-s)*y==0
def test(L,b,H,m,c,d):
 A=c+p*(b+L*z)+q*(b+L*y)+s*(L*y-b)
 B=d+p*(H*h-m)+(1-p)*(m+H*x)
 assert L*y>b and H*h>m
 return (9+8*A+B)/18,(1+A)/2,(1+B)/2
e=F(1,100000)
low=min(test(*(u+i*e for u,i in zip((L,b,H,m,c,d),signs)))[0] for signs in product((-1,1),repeat=6))
U=F(234843,100000)
assert U**2>(8*(L+e))**2+(H+e)**2 and U>max(8*(L+e)+m+e,8*(b+e)+H+e)
high=(9+8*(c+e)+d+e+U)/18
print('weights',*[float(a) for a in (p,q,s)])
print('center',*[float(a) for a in test(L,b,H,m,c,d)])
print('lower, upper, gap',*[float(a) for a in (low,high,low-high)])
assert low>F(6374535,10**7) and high<F(6373419,10**7)
assert low-high>F(1117,10**7)
```
