from fractions import Fraction as F
U,V,a,e=map(F,['.005','.19','.79','.000000001'])
w=F('.008'); N=90000
assert N+10000==100000
s=U+(V-U)*w
assert s<F('.5') and s*(1-w)>=U
assert F('.0308')**2<U*V<F('.0309')**2
H=(V-U)**2/(U*(1-U))
# Exact integrals on the unit interval for Beta(3,3)
def integral(c):
 return sum(F(v,i+1) for i,v in enumerate(c))
assert integral([0,0,30,-60,30])==1
assert integral([0,30,-60,30])==F(5,2)
assert integral([120,-480,480])==40
for D,limit in [(F('.97'),641),(F('.90'),442)]:
 lower=1/(N*(H+(1-D**2)*V*F(5,2)/w)+40/w**2)
 assert lower>F(limit,10**9)
 print('empty lower floor in billionths',D,int(lower*10**9))
for p,limit in [(w,593),(w/2,297)]:
 risk=(a*V*p+e)/(N*(a*V)**2)+(e/(a*V))**2
 assert risk<F(limit,10**9)
 print('filled upper ceiling in billionths',p,int(risk*10**9)+1)
assert a*V*w*N>108
for p,limit in [(F(1,37963),F('.459')),(F('.01'),F('.537'))]:
 s=U+(V-U)*p
 h=(V-U)**2/(s*(1-s))
 g=U*V/(s*p*(1-p))
 r=((a*V-e*(U+V))**2/(a*V*p+e)-h)/g
 assert r>1-limit**2
 print('R floor ppm and empty D ceiling',int(r*10**6),limit)
