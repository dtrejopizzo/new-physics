from fractions import Fraction as F
x=F(192,100)
s=t=F(1)
for k in range(1,31):
    t*=x/k
    s+=t
s+=t*x/31/(1-x/32)
v=1-(F(22,7)/17)**2/2
bias=2*F(1493,10**6)*F(7258,1000)+2*F(4,1000)+F(8,100)**2
risk=112*s/(100000*v*v)+bias*bias
assert risk<F(93,10000)
passive=2*(F(56,625)+F(87,1250))*625/100000
assert passive==F(199,100000)
assert passive+(2*F(1,10)**2+F(2,100))**2==F(359,100000)
print('millionths: pulse order upper',1+int(risk*10**6),'balanced upper 1990, imperfect balanced upper 3590')
