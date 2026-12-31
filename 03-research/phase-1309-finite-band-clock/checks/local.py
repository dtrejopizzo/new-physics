from fractions import Fraction as F
pi=F(22,7)
q=F(3,10000)
assert 20*q/289>F(1,9)**5 and q*58**2>1
assert 34*F(8,100)*58<158 and 158+36*(3+F(58,6))==614
assert (4*pi)**2*F(8,3)<24**2
loss=q+16*pi**4/(3*60**4)
assert loss<F(341,10**6)
T=F(135,10000)
assert 6*F(9,2)*6/T<=12000 and 6*F(9,2)*614/T**2<10**8
assert (1-F(341,10**6))**3-F(481,100000)-F(4,1000)>F(99,100)
assert 2**40>10**12 and 11*98000*F(1,10**24)<F(2,10**9)**2
assert F(4354,10**6)+F(8,10**9)<F(4355,10**6)<F(1,226)
print('capture loss < .000341; six-line controls fit; transcript TV < 2e-9; risk < .004355')
