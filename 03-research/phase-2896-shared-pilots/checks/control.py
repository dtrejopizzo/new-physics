from fractions import Fraction as F
from math import isqrt
S=10**15
def root(x):
 return F(isqrt(x.numerator*S*S//x.denominator),S)
def box(p,q,lo,hi):
 r=F('.195')*lo;s=F('.195')*hi
 a=root(p*(1-s*q));A=root(q*(1-r*p))+F(1,S)
 b=root((1-q)*(1-s*(1-p)));B=root((1-p)*(1-r*(1-q)))+F(1,S)
 l=b*p+a*(1-q);L=B*q+A*(1-p)
 k=(b-A)/L;K=(B-a)/l
 assert 1<k<=K<F('1.3')
 e=F(3,10**9)
 j=J=F(0)
 for mass,der in [('0','.1501'),('.205','-.0349'),('.795','-.1152')]:
  c,t=F(mass),F(der)
  low=min(c+t*p,c+t*q)-e
  high=max(c+t*p,c+t*q)+e
  j+=(abs(t)-2*e)**2/high
  J+=(abs(t)+2*e)**2/low
 y=F('.00095')/high
 Y=F('.00095')/low
 base=r/L**2;top=s/l**2
 gain=k*k*r/(1-r);G=K*K*s/(1-s)
 m=(j+y/(q*(1-q))-top)/G
 M=(J+Y/(p*(1-p))-base)/gain
 assert F('.25')<m<=M<F('.30')
 assert base+gain/4>J
 assert Y*2*(2-r)/r<F('.024')
 assert (1-F('.024'))*(1-K*q)-F('.024')*K/(2-s)-F('.30')*K/(1-s)>0
 return m,M
bounds=[box(F(i,100000),F(i+1,100000),F(j,10000),F(j+1,10000)) for i in range(12900,13100) for j in range(9940,9960)]
print('boxes',len(bounds),'ratio ppm',int(min(x for x,y in bounds)*10**6),int(max(y for x,y in bounds)*10**6)+1)
m,M=box(F('.13'),F('.13'),F('.995'),F('.995'))
print('center ratio ppb',int(m*10**9),int(M*10**9)+1)
print('pilots',int(m*80000)+1,int(M*80000)+1)
assert 21579<m*80000<=M*80000<21580
