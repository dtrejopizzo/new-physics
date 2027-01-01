from fractions import Fraction as F
from math import comb
Q=10**22
def up(x):
    return F(-(-x*Q//1),Q)
def down(x):
    return F(x*Q//1,Q)
def power(x,n):
    a=F(1)
    while n:
        if n%2:a=up(a*x)
        x=up(x*x)
        n//=2
    return a
def expneg(x):
    t=a=F(1)
    for j in range(1,65):
        t=t*x/j
        a+=t
    return up(1/a)
N=100000
def check(h,k,sine=F(1)):
    m,l,gap=16*k,32,4
    delta=omega/2
    noise=2*k*57*F(1,20)**2/F(93,100)**2
    V=m+2*m*(F(708,1000)*delta+delta**2)+noise
    E=k*F(26,10)*F(1,5)
    N=100000-64
    L=72*k
    t=rho*m-h-E
    assert t>0
    var=m-rho**2*(m//2+(m//4)*(1-omega**2/2)**2)+noise
    reject=2*expneg(t*t/(2*(var+2*t/3)))
    tau=F(899,900)
    c=L//k
    u=F(9,10)
    v=[F(1,10)]+[F(0)]*(k-1)
    q=power(tau,c)
    q0=down(tau**c)
    g=down(F(999,1000)**(c-1))
    g1=up(g+F(1,Q))
    for _ in range(N//c):
        assert (1-q0)/10>=g/9000 and (1+9*q)/10>=g*F(999,1000)
        a=up(u*(9+q)/10+sum(v)*9*(1-q0)/10)
        b=up(u*((1-q0)/10-g/9000)+sum(v)*((1+9*q)/10-g*F(999,1000))+v[-1]*g1*F(999,1000)*reject)
        w=[up(x*g1*F(999,1000)) for x in v[:-1]]
        w[0]+=up(u*g1/9000)
        u,v=a,[b]+w
    v=sum(v)
    n=N//c-k+1
    rare=n*comb(L-1,7)*F(1,9000)**3*F(1,1000)**4
    a=F(31415,10000*l)
    D=1/(2*(a-a**3/6))
    wrong=0
    for j in range(7):
        factor=sum(pi*F(1,9000)**rises*F(1,1000)**(j-rises)
            for pi,rises in [(F(9,10),(j+1)//2),(F(1,10),j//2)])
        factor*=power(F(8999,9000),L-1-j)
        mass=comb(L-1,j)*factor
        t=max(F(0),F(98,100)*h*sine-D*j-F(1415,1000)*E)
        wrong+=34*n*mass*expneg(t*t/(2*V))
    return [up(x) for x in (reject,u+v,rare,wrong,u+v+rare+wrong)]
def lower_power(x,n):
    a=F(1)
    while n:
        if n%2:a=down(a*x)
        x=down(x*x)
        n//=2
    return a
x=F(8999,9000)
control=down(F(9,20)*(2*lower_power(x,N//2-1)-power(x,N-1)))

# pi enclosure via Machin, alternating partial sums
def atan_bounds(q):
    t=sum(F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(8))
    return t,t+F(1,17*q**17)
a,b=atan_bounds(5)
c,d=atan_bounds(239)
assert F(31415,10000)<16*a-4*d<16*b-4*c<F(22,7)
assert F(1415,1000)**2>2
eta=F(97,100)
l=32
omega=F(22,7*l)
rho=F(95,100)
assert (eta*(1-omega**2/8))**2>=rho**2*(1+(2*omega)**2)
startup=up(100000*expneg(F(31)))
print('upper startup units 1e-22',int(startup*Q))


assert F(708,1000)**2>F(1,2)

assert 2*(1+1/F(38,10))<F(26,10)
assert F(95,100)/(1+omega/5)>F(93,100)
assert 40+16*(F(22,7)**2/16+40*omega**2)<57
assert 1-F(22,7*16)**2/2>F(98,100)
for deg,h,s in [(90,72,F(1)),(82,75,F(927,1000))]:
    assert s*s<=1-F(90-deg,180)*F(22,7)
    vals=check(h,6,s)
    upper=up(vals[-1]+startup)
    lower=down(control*F(180-deg,90))
    print('degree h',deg,h,'upper units 1e-22',*[int(v*Q) for v in vals],int(upper*Q))
    print('control lower units 1e-22',int(lower*Q))
    assert upper<lower
    if deg==90:
        assert 2*upper<lower
