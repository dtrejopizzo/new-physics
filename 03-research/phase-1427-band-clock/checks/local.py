from fractions import Fraction as F
m=303000
eps=F(8,64)**16
assert m*eps**2<1
tv=2*m*eps
assert tv<F(1,10**8)
loss=tv/25
root=F(1161,100000)
assert root**2>F(134598,10**9)
upper=(root+F(1,2000))**2+loss
lower=F(160366,10**9)-loss
assert upper<F(146653,10**9) and lower>F(160365,10**9)
assert 100*upper<92*lower
d=F(13,100)
alias=(d-d**3/6)**2/100
assert alias>F(160366,10**9)
print(eps,tv,upper,lower,alias)
