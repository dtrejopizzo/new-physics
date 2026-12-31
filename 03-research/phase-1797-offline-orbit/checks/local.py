from fractions import Fraction as F
v=F(999,1000)**2*F(9995,10000)*(1-F(3746370,10**9))
s2=1-v*v
assert F(11,100)**2<s2<F(112,1000)**2
r=F(100,111)
K=512
alias=4*r**(K-2)/(F(11,100)*(1-r**K))
floor=1-F(112,1000)-alias
n=50000
risk=16*(4-v*v)/(n*v*v)
def up(x):
    return -(-x*10**9//1)
print('visibility lower ppb',int(v*10**9))
print('alias upper 1e-18',-(-alias*10**18//1))
print('information floor ppb',int(floor*10**9))
print('calibrated gain upper ppb',up(1/floor))
print('mean squared chord upper ppb',up(risk))
assert 1/floor<F(1127,1000) and risk<F(1,1000)
