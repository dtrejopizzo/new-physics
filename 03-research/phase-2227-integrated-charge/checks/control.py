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
def check(m,h,l,gap,rho,B,sigma):
    assert l%B==0 and 1<=B<=l//2
    omega=F(22,7*l)
    rho*=1-omega**2*(B*B-1)/24
    V=m*(1+sigma**2/B)
    N=100000-64
    assert rho*m>h
    assert m%(4*l)==0
    L=4*m*(l+gap)//l
    reject=2*expneg((rho*m-h)**2/(2*V))
    tau=F(899,900)
    k=4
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
    a=F(31415,10000*l)*B
    D=B/(2*(a-a**3/6))+B*B*omega/8
    wrong=0
    for j in range(7):
        factor=sum(pi*F(1,9000)**rises*F(1,1000)**(j-rises)
            for pi,rises in [(F(9,10),(j+1)//2),(F(1,10),j//2)])
        factor*=power(F(8999,9000),L-1-j)
        loc=(l-1)*(2*m//l)
        for i in range(j+1):
            mass=comb(loc,i)*comb(L-1-loc,j-i)*factor
            t=max(F(0),h-F(1415,1000)*D*i)
            wrong+=6*n*mass*expneg(t*t/(4*V))
    return [up(x) for x in (reject,u+v,rare,wrong,(u+v)/2+rare+wrong)]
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

for B,h in [(2,94),(4,94),(8,93),(16,94)]:
    vals=check(128,h,32,4,rho,B,F(1,4))
    bound=up(vals[-1]+startup)
    print('width threshold',B,h,'upper units 1e-22',*[int(v*Q) for v in vals],int(bound*Q))
    if B<=8:
        assert bound<control
    else:
        assert bound>control
print('cut lower units 1e-22',int(control*Q))
# Single-record blind-time converse with balanced integer gaps.
for spacing in (1000,1200,1500,2000):
    k=1+(N-1)//spacing
    g,r=divmod(N-1,k-1)
    q=F(9,10)+lower_power(F(899,900),g)/10
    q1=F(9,10)+lower_power(F(899,900),g+1)/10
    risk=down(F(9,20)*lower_power(q,k-1-r)*lower_power(q1,r))
    print('spacing capacity shorter-gap longer-count',spacing,k,g,r,'risk lower units 1e-22',int(risk*Q))
assert risk>F(45,10000)
