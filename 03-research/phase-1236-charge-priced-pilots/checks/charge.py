from fractions import Fraction as F
from collections import Counter
s='1110100000'
rows=[s[i:]+s[:i] for i in range(10)]
for i in range(10):
    c=Counter(x[max(0,i-1):i+2] for x in rows)
    assert len(c)==2**(2 if i in (0,9) else 3) and min(c.values())>=1
assert all(x.count('1')==4 for x in rows)
z=F(6,1000)
tail=F(80,3)*z*z/2/(1-z/3)
assert tail<F(1,2000)
hi=F(4,5)*(F(1,5)+F(25,10000)+20*F(25,10000))
lo=F(4,5)*(F(3,10)*F(98,100)-F(25,10000)-20*F(75,100000))
cut=F(212,1000)
assert min(cut-hi,lo-cut)>F(9,1000)
assert 14*F(7,10)-20<-4 and 5*F(7,4)-15<-4
print('Pilot charge cap',4*21000,'drifts',hi,lo,'threshold',cut)
