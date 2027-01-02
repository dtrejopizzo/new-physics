from fractions import Fraction as F
from math import factorial
N=100000
p=F('.99')
eta=F('.8')
T=8192
e=F(1,4096)
assert 16*F(985,970)/(3*F(T,800))**6<e**2
S=F(2,3)*F('.97')**3
assert p*S>F('.60')
v=(1-p/2)**2
assert v>F('.255')
for t in (-1,0,1):
 for weight in [S,F(1)]:
  vac=v+weight*(p*(1+t)-p*p)/4
  assert max(0,1-p)<=vac<=1-p/2
  assert 2*(1-p/2-vac)+vac+(p-1+vac)==1
def tail(gap,width,multiple):
 assert gap>0
 x=2*N*gap**2/width**2
 return multiple/sum(x**j/factorial(j) for j in range(50))
threshold=F('.176')
null=eta**2/4+8*e
alt=eta**2*F('.60')/2-8*e
fa=tail(threshold-null,F(2),1)
miss=tail(alt-threshold,F(2),1)
assert max(fa,miss)<F(1,10000)
rv=F('.01')+4*e/eta**2
rx=F('.03')+4*e
err=tail(F('.03'),4/eta,4)+tail(F('.01'),1/eta**2,2)
assert err+miss<F('.005')
assert (F('.23')*(v-rv)-rv)**2>2*rx**2 and F('.23')*(v-rv)>rv
print('p, lower fourth overlap, lower visibility',p,S,p*S)
print('null upper, alternative lower, threshold',null,alt,threshold)
print('false alarm and miss each below 1/10000')
print('joint failure upper millionths',int((err+miss)*10**6)+1)
print('disk radius below .23, wT',T)
