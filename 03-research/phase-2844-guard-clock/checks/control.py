from fractions import Fraction as F
pi=F(22,7)
d=F('2.4')
guard=F(32)+5*d/8
assert guard-d+3*d/8==32
clock=2*guard+1
duration=clock+30*F('.07')
assert clock==68 and duration==F('70.1')
assert F('3.5')*pi/(2*d)<F('2.3')
assert 2080*3*F('1.733')*pi/(8*d)<1771 and F('1.733')**2>3
assert pi/F('.07')<45 and (pi/F('.07'))**2<2020
# all accumulated errors below in millionths
capture=F('.15')
layers=30*F('.012')
port=F('.25')
err=capture+layers+F('1.5')*port
assert F('1.265')**2>F('1.6')
total=F('5.320')+F('1.265')*err
assert total<F('6.5') and (F('.6')+total/10**6)*total<4
assert F('2.1')*F('.17')**2<port**2
print('clock, connected plus routing',clock,duration)
print('operator error ppm',err)
print('HS ceiling billionths',int(total*1000)+1)
print('endpoint TV ceiling billionths',int((F('.6')+total/10**6)*total*1000)+1)
