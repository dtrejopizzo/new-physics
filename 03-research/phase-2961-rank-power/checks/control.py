from fractions import Fraction as F
from math import factorial
def invexp(x):
 return 1/sum(x**i/factorial(i) for i in range(60))
n,a=80000,F('.15')
mean,t=F('.034'),F('.08')
assert mean**2*n*a*a>=2
full=invexp(n*a*a*t*t/2)
e=F('.19')
x=a*e
bit=8*invexp(n*x*x/(8+F(16,3)*x))
assert full+bit<F('.01')
print('joint error upper ppm',int((full+bit)*10**6)+1)
k=F('.98')
for v in [F(1,64),F('.95')]:
 d=v+(1-v-F('.01'))/2+F('.01')/4
 assert F('.5')<d<1
 if v>F('.9'):
  lower=k*(v-32*F(1,10**9))-4*e
  assert lower>0
  print('high vacancy information floor ppm',int(lower**2/7*10**6))
 else:
  h=(a*v*k)**2/d
  # exp(x) <= (1-x/m)^(-m)
  power2=F(1,100)/(1-100000*h/100)**100
  assert power2<F('.18')**2
  assert F(1,100)/(1-400000*h/1000)**1000<F('.99')**2
  print('low vacancy power below .18 at 100000, below .99 through 400000')
def certify(sums,counts,radius,threshold):
 # Four vector sums in order --,-+,+-,++. Balanced counts.
 assert len(sums)==4 and counts==20000 and threshold>=0
 rows=[]
 assert len(set(map(len,sums)))==1
 for y in zip(*sums):
  rows.append(tuple(F(sum(u*v for u,v in zip(y,signs)),4*counts)/a
                    for signs in ((-1,-1,1,1),(-1,1,-1,1))))
 z=(radius+threshold)**2
 l=sum(x*x for x,y in rows)-z
 r=sum(y*y for x,y in rows)-z
 b=sum(x*y for x,y in rows)
 return l>0 and l*r>b*b
# Synthetic corner sums of the two signed moments, not observations.
for yscale,ok in [(1,True),(0,False)]:
 sums=[(i*2700,j*2700*yscale) for i in (-1,1) for j in (-1,1)]
 assert certify(sums,20000,2*e,F('.5'))==ok
print('synthetic full and dropped quadrature decisions OK')
