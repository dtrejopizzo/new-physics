"""Flag charge audit and rational bounds for the mixed projection theorem."""
from fractions import Fraction as F
from pathlib import Path
# Replay the reviewed two-site calculation under isolated Python.
source=Path(__file__).with_name('recipient.py')
ns={}
exec(compile(source.read_text(),str(source),'exec'),ns)
for row in (ns['f'],ns['h']):
    for a,x,y in row:
        charge=tuple(bin(y & (5<<l)).count('1')-bin(x & (5<<l)).count('1') for l in (0,4))
        assert charge==((-1,0) if a==0 else (0,-1))
g=F(4,15)
h=F(8,25)
tau=F(1,200)
B=F(26,75)+16*g*tau
assert B==F(46,125)
assert 32*h/9 < F(107,100)**2
assert 64*F(7,20)*tau < F(34,100)**2
assert (F(107,100)+F(2,3)*F(34,100))**2 < F(17,10)
margin=F(4,3)*g-F(4,9)*B-F(8,45)-F(17,10)/125
assert margin==F(7,11250)
n=401
total=sum(F(1,300 if i%2 else 400)**2 for i in range(1,n+1))
assert total<F(1,125) and F(1,300)<tau
assert 3*n-1==2*601
print('endpoint flag charges verified')
print('margin',margin,'example leakage',total)
