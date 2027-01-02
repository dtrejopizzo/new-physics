from fractions import Fraction as F
def envelope(j,d,t):
 j=min(j,d)
 if not j:return F(0)
 a=max(j,2*j/d-1)
 return j/((1-t)*(1+t*a))
from math import isqrt
g=F('.000365')
R=F('.35')
def budgets(E):
 root=F(isqrt(int(E*10**16))+1,10**8)
 r=F('.895')*F(4,7)*F('1.000001')*root+F(1,10**8)
 d=F('.112072')*r*r+2*r*g+g*g
 T=d/(2*(1-r*r-g*g))
 return T/(1-T),d
def price(j,d,G):
 a=F('.8')-G
 return max(a*a*envelope(j,d,R*a),G*G*envelope(j,d,F('.64')+R*G))
for E in [F('.57'),F('.6'),F('.65'),F('.68'),F('.7'),F('.72')]:
 j,d=budgets(E)
 v,h=min((price(j,d,F(i,1000)),i) for i in range(280,321))
 risk=1/(100000*v+(F(22,7)/R)**2)
 print(E,h,int(j*10**9)+1,int(d*10**9)+1,int(risk*10**9))
# uniform per-shot charge through Emax plus expected budget
for cap in [F('.75'),F('.8'),F('.9'),F('1')]:
 r2=F('.895')**2*F(4,7)**2*F('1.000001')**2*cap+F('.0000001')
 _,dmax=budgets(cap)
 ratio=1/(2*(1-r2-g*g)-dmax)
 _,d=budgets(F('.70'))
 v,h=min((price(ratio*d,d,F(i,1000)),i) for i in range(280,321))
 print('peak',cap,'ratio millionths',int(ratio*10**6)+1,'slope',h,'risk billionths',int(10**9/(100000*v+(F(22,7)/R)**2)))
assert risk>F('.002116')
assert ratio<F('.691') and h==303
v=price(F('.691')*d,d,F('.303'))
assert 1/(100000*v+(F(22,7)/R)**2)>F('.002059')
for i in range(11):
 for k in range(11):
  p,q=F(i,10),F(k,10)
  s=(p+q)/2
  if not 0<s<1:continue
  for l in range(11):
   overlap2=p*q*F(l,10)
   delta=(p-q)/2
   T2=s*s-overlap2
   J=T2/s+delta**2/(1-s)
   assert J<=1 and J**2<=T2*(1+J)**2
print('asymmetric Gram checks',119*11)
