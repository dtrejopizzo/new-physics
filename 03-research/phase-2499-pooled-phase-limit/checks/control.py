from fractions import Fraction as F
a=[F(785,1000)]
for n in range(9):
    a.append(a[-1]*F((2*n+1)**2,4*(n+1)*(n+2)))
m=2000
def err(i):
    x=F(i,m)
    return x+F(1,m)-sum(v*x**(2*j+1) for j,v in enumerate(a))
assert max(map(err,range(m)))<F(109,1000)
def upper(i):
    t=F(i+1,m)
    b,c,a=t**2/3,t**4/3,t**4/6
    u=1-F(i,m)
    o=(1+3*u**4+2*u**2)/6
    return 12*c*b*(b+c)**2+6*c*c*b*b/256+24*(c*b*b*a+c*c*b*o)+F(12,16)*(c*b*b*a+c*c*b*o+b**3*a+c**3*o)
v=max(map(upper,range(m)))
print('weighted upper thousandths',v*1000//1+1)
print('scaled cost thousandths',100000*F(109,1000)**2*v*1000/(4*F(74,100)*256)//1+1)
assert v<F(908,1000)
assert 100000*F(109,1000)**2*v/(4*F(74,100)*256)<F(1424,1000)
# Bernoulli on 200 groups of 1000 factors
assert (1-F(1424,200000))**200>F(23,100)
assert F(88,100)**2>F(77,100)
assert sum((-1)**j*F(1,(2*j+1)*k**(2*j+1)) for j in range(6) for k in (2,3))>F(785,1000)
print('Overlap and angular constants OK')
