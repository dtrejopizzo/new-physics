from fractions import Fraction as F
R=F('.35')
L=F(980000000000000000,1491620129521188978079)
for tag,U,a in [('small',F('.000653297834'),F('.006')),('large',F('.000656404582'),F('.0024'))]:
    upper=U+a*a*R**2
    lower=L+(R**2/5-L)*(a-a**3/6)**2
    print(tag,'angle',a,'upper ceiling and lower floor in trillionths',-(-upper*10**12//1),int(lower*10**12))
    assert upper<lower
x=F(3,8)
assert (x+F(1,2))**2==1+x*x-x==F(49,64)>F(3,4)
