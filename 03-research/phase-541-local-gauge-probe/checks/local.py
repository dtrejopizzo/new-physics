from fractions import Fraction as F
T=10**14
w=F(1,8388608)
# carrier 16, energy offset within [-4,4]
assert F(4,5)**2 < F(12,16) and F(20,16)<F(5,4)**2
assert F(1,32)*F(5,4)**3 < F(1,10)
assert F(3,32**2)*F(5,4)**5 < F(1,10)
assert F(10*16*(3+8+46),6) == 1520
tail=F(4,10**8)
assert F(2*1520**2,3)/(w*(T-2))**3 < tail**2
e=4*2*2*tail
eta=F(1,1000)
A=(1-eta**2/2)**4
H=F(71,100)*(A-e)**2
dist=2*e/(A-e)+F(29,100)*eta**2/H
assert H>F(7,10)
assert dist<F(4,10**6)
print('two-sided flight duration',2*T)
print('joint error upper',e)
print('admission lower ppb floored',int(H*10**9))
print('conditional distance upper ppb rounded up',1+int(dist*10**9))
