from fractions import Fraction as F
n=98000
T=F('.0135')
C=2*F('5.25')*T+F('6.1875')*F('.00347')
noise=4*800*F('.000006')*C
assert noise<F('.00328')
assert (1-F('.000377'))**6-noise-F('.004')>F('.99')
assert 1-4*800*F('.00002')*C-F('.004')<F('.99')
assert T+F('.00347')+F('.0034')<F(1,49)
assert n*(1+2*T+F('.00347'))>100000
assert (1-T)/F('.000006')>50000
assert 14*n*F(1,10**24)<F(2,10**9)**2
assert 6*24*314*F(1,10**12)<F(46,10**9)
assert 6*n*24*10*F(1,10**18)<F(1,10**9)
assert F('.004354')+4*F(49,10**9)<F('.004355')<F(1,226)
print('ordered source: noise < .00328; gain > .99; TV < 49e-9; risk < .004355')
