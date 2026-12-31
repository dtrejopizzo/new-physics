from fractions import Fraction as F
n=98000
assert F(3,10000)+16*F(22,7)**4/(3*52**4)<F(377,10**6)
assert 158+36*(3+58*30/(52*F(314,100)))<650
assert 27*650/F(135,10000)**2<10**8
assert (1-F(377,10**6))**3-F(881,100000)>F(99,100)
b=F(9,73)**36/219
assert 1/F(135,10000)-1>73
assert n*n*b<F(1,10**24)
assert 2*n*b<F(1,10**24)
assert 6*12*314*F(1,10**12)+6*4*314*2*F(1,10**12)+6*n*4*F(1,10**24)<F(5,10**8)
assert 6*n*12*10*2*F(1,10**18)<F(1,10**9)
assert F(4355,10**6)+4*F(51,10**9)<F(4356,10**6)<F(1,226)
print('shared rails: taper loss < .000377; Gram trace error < 1e-24; added TV < 51e-9; risk < .004356')
