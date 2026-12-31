from fractions import Fraction as F
pi=F(22,7)
Q=F('.12')
p=F('.02')
a=F('.2')
N=50000
h=F(".00006")
first=(h+F('.00025'))*pi/2+F('.00025')
later=5*((h+F(".00125"))*F("9.4")+F(".00025"))**2
bias=2*(first+later+F('.0005'))
L=lambda t:1-(1-t)**6
m=N*F('.09')*L(Q)/Q
assert m>20000
risk=2*(1/m+3/m**2+F(1,10**10)+bias**2)
eff=p+(1-p)*Q
floor=4/(2*N*eff*(1+1/(1-2*a*a))+2*pi*pi/a**2)
for x in [m,first,later,bias,risk,floor,eff,(L(F('.092'))-F('.092'))/(1-F('.092'))]:
    print(x*10**9//1,x*10**9//1+1)
assert risk<floor
assert pi*F('1.733')/F('.58')<F('9.4')
assert risk<F('.000133') and floor>F('.000136')
assert 2**40>10**10
