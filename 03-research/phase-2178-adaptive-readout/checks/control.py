from fractions import Fraction as F
q=F(9702,10000)
u=F(53,100)
l=1-u
R=F(15,100)
def lower(r):
    x=(r/R)**2
    factor=1+x/3+5*x*x/(33*(1-x))
    trace=F(3,4)*(F(10,3)+F(30,17)+F(5,4)+1)
    return 18/(q*q*trace*factor+42/(20000*r*r))
def inv(n,b):return (1+3/(n*b))/(n*b)
def upper(e,h,m):
    g=l/(1-u*e)
    c0=(3*h-F(7,10))/2*g
    c1=F(7,10)
    c=(c0+c1)/2
    a=q*q*2*l*e*(1-l*e)
    L=F(85,100)*inv(m,a)/(4*c*c)
    err=(1-c0/c*F(149,150))/10
    D=2*u*(1-e)
    b=1-(1-D)*F(995,1000)
    V=1-h+F(7,15)*(F(1,100)+2*D)
    t=1-b/2
    return 40000*(3*V*inv(20000-m,q*q)/t**2+R*R*((L+(err+(F(6,1000)+D/10)/(1-b))**2)/t+(b/(2*t))**2+F(1,10**12)))
floor=lower(F(68,1000))
print("floor millionths",int(floor*10**6))
assert floor>F(29807,10000)
for e in (950,980,990,995,1000):
    row=[upper(F(e,1000),F(h,1000),2500) for h in (650,685,695,700)]
    print(e,[int(v*10**6)+1 for v in row])
    if e==990:
        assert row[2]<floor
