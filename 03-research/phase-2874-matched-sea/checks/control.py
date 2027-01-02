from fractions import Fraction as F
p=F(13,20)
a1,a2=F(1,100),F(12,100)
eta=F(4,5)
assert p+a1+a2<eta
R=50000
assert R**3>10**14
assert F(2,3)*F(10,6)**2<4
assert (2+1)**2+2**2<25
err=F(5,10**7)
# per endpoint density trace norm <= 4 sqrt(2) err
delta=6*err
assert F(4)**2*2<36
score_error=3*delta
for a in [F(0),a1,a1+a2]:
 x=[1-a-p,a+p,0,0]
 y=[(1-a)*(1-p),a*(1-p),(1-a)*p,a*p]
 assert min(x+y)>=0 and sum(x)==sum(y)==1
 J=sum((i-j)**2/(2*(i+j)) for i,j in zip(x,y) if i+j)
 print('sea',a,'information',J,'finite interval',J-score_error,J+score_error)
 if a==0:assert J==p
 elif a==a1:assert p-J-2*score_error>F('.00016')
 else:assert J-p-2*score_error>F('.0085')
