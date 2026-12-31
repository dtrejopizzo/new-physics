from fractions import Fraction as F
N=100000
b,V,h=F(54,1000),F(195,1000),F(130,10000)
assert F(9,10)*F(216,1000)<V
assert (V-F(145,1000))**2/F(69,1000)**2+h*h/F(19,1000)**2<1
def info(p):
    return (1-b)/(1-p)+b/p+(1-2*b)**2/(p+b-2*p*b)
p=b+V
assert (1-b)/(1-p-h)**2<(1-2*b)**3/(p+h+b-2*(p+h)*b)**2
# E|u|/h = 1/2 - 2/pi^2 < .3
I=F(7,10)*info(p)+F(3,10)*info(p-h)
lower=1/(I+10/(N*h*h))
P=F(270,1000)
def upper(e):
    x=(1-e)*P+e*b
    return x*(1-x)/(1-e)**2
for e in [F(0),F(1,100),F(2,100),F(3,100)]:
    print('swap',e,'upper millionths',1+upper(e)*10**6//1)
print('direct lower millionths',lower*10**6//1)
robust=(upper(0)+N*(F(1,200)*F(193,10000))**2)/F(199,200)**2
print('unknown swap upper millionths',1+robust*10**6//1)
assert lower>F(2006,10000)
assert upper(0)<F(983,1000)*lower
assert robust<F(2001,10000)
assert upper(F(3,100))>lower
