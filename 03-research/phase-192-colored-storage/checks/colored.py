from fractions import Fraction as F
N=50000
s=F(17,100)
v=4*s*s
L=8*s*s*16
assert L<=4
lam=F(1,64)
exponent=N*lam*(F(16,100)-v/(1-8*lam))
term=total=F(1)
for i in range(1,80):
    term*=exponent/i
    total+=term
tail=3/total
print('variance',v,'norm cap',L,'exponent lower',exponent)
print('tail upper trillionths',-(-10**12*tail//1))
assert F(828,10**6)+4*tail<F(829,10**6)
