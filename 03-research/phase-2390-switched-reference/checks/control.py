from fractions import Fraction as F
for k in range(4):
    assert 1j**((k+1)%4)+1j**((k-1)%4)==0
for q in (F(1,10**6),F(2,5),F(1,2)):
    x=q*q
    assert 2*(x/(1-x)+2*x*x/(1-x)**2-(x/(1-x))**2)==2*x/(1-x)**2<=4*x/(1-x)
for n,B,a,limit in [(25000,4,1,'.101'),(25000,2,F('.6'),'.071'),(12500,4,1,'.202')]:
    upper=4*B*B/(n*a*a*F('.4')**4*(1-F('.08')**2/2)**2)
    assert upper<F(limit)
    print(n,B,upper)
for cap,limit in [(25000,'.9999998'),(50000,'.9999997')]:
    lower=1/(1+F(4*cap,10**12-1))
    assert lower>F(limit)
    print(cap,lower)
