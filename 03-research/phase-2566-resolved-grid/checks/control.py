from fractions import Fraction as F
for m in range(2,33):
    L=2*m+1
    assert len({a%L for a in range(1-m,m)})==2*m-1
    assert sum(a*b==0 for a in range(m) for b in range(m))==2*m-1
m=4
p=1-F(9,32)
v=F(1,2)
c=q=F(9,10)
A=1000*v*v*q*q
B=1000*c*c*q*q
paid=32000*p*v*v+9*A*B/(A+B)
base=41000*p*v*v
assert paid<base and p==F(23,32)
assert F(1,2)**2<p and c*c*q*q>p*v*v
A=F(36500,32)*v*v*q*q
B=500*c*c*q*q
revised=36500*p*v*v+9*A*B/(A+B)
assert revised>base
print('revised',revised,'revised ratio',revised/base)
print('resolved fraction',p,'paid',paid,'signal-only',base,'ratio',paid/base)
