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

def trial(m,h,drift):
    L=2*m+12
    n=(N-64)//L
    b=F(1415,1000)*m*drift+F(52,100)
    d=F(22,7*64)
    noise=2*(2*m+64)*F(1,20)**2/F(93,100)**2
    V=m+2*m*(F(708,1000)*d+d*d)+noise
    t=F(95,100)*m-h/F(93,100)-b
    assert t>0
    var=m-F(95,100)**2*m*(F(1,2)+F(1,4)*(1-2*d**2)**2)+4*m*drift+noise
    reject=expneg(t*t/(2*(var+2*t/3)))
    tau=F(899,900)
    q=power(tau,L)
    q0=down(tau**L)
    g=down(F(999,1000)**(L-1)*(1-reject))
    M=[[up((9+q)/10),up((1-q0)/10)],[up(9*(1-q0)/10),up((1+9*q)/10)]]
    P=[down(g/9000),down(g*F(999,1000))]
    U=[up((g+F(1,Q))/9000),up((g+F(1,Q))*F(999,1000))]
    u,v,a,c=F(9,10),F(1,10),F(0),F(0)
    assert 0<reject<1 and M[0][1]>=P[0] and M[1][1]>=P[1]
    for _ in range(n):
        u,v,a,c=(up(u*M[0][0]+v*M[1][0]),
                 up(u*(M[0][1]-P[0])+v*(M[1][1]-P[1])),
                 up(a*M[0][0]+c*M[1][0]),
                 up(a*(M[0][1]-P[0])+c*(M[1][1]-P[1])+u*U[0]+v*U[1]))
    miss=u+v+(a+c)/(1-reject)
    wrong=n*comb(L-1,7)*F(1,9000)**3*F(1,1000)**4
    for j in range(7):
        mass=comb(L-1,j)*sum(pi*F(1,9000)**rises*F(1,1000)**(j-rises)
            for pi,rises in [(F(9,10),(j+1)//2),(F(1,10),j//2)])
        t=max(F(0),h/F(1071,1000)*F(707,1000)-b-F(511,100)*j)
        wrong+=6*n*mass*expneg(t*t/(2*V))
    return [up(x) for x in (reject,miss,wrong,miss/2+wrong)]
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

assert F(105,100)*(1+omega/5)<F(1071,1000)
assert 296+16*(F(22,7)**2/16+296*omega**2)<352
a=F(31415,320000)
assert 1/(2*(a-a**3/6))<F(511,100)
assert 2*F(707,1000)**2<1
# A lower bound for every adaptive schedule from zero or one bright cell.
lo=down((F(9,10)*lower_power(x,N-1)+F(2,10000)*lower_power(x,N-2)
         +(N-2)*F(1,10**7)*lower_power(x,N-3))/2)
print('adaptive floor, fixed cut floor units 1e-22',int(lo*Q),int(control*Q))
for drift in (F(0),F(1,100),F(3,200),F(2,100)):
    v=trial(144,109,drift)
    risk=up(v[-1]+startup)
    print('drift',drift,'upper units 1e-22',*[int(x*Q) for x in v],int(risk*Q))
    if drift<=F(3,200):
        assert lo<risk<control
    else:
        assert risk>=control
