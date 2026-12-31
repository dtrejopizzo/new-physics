from fractions import Fraction as F
n,b=100000,2500
a,m=F(1,105),255
q,J,K,H,v=F(211,1600),F(32413,181600),F(3,2),F(900,271),F(49,50)
u=a*a*b*J
x=1-a*a*(K/3+b*J+2*K*H)
y=1-K*m*a*a/2
for L,f in [(400000,F(1,10)),(450000,F(1,5)),(500000,F(1,4)),(1000000,F(1,2))]:
    z=1-F(b,L)
    t=f/(2*L)
    e=b*t
    p=n*t*t/2
    A=(z+z*z)/2-2*e
    D=z-2*e
    s=F(199,200)*(1-e)
    X=s*J/q*A*A*x*x/(1/(m*v*v*u)+F(m-1,m)*((1-D)/(2*u)+D))
    Y=s*J/q*v*v*y*y/(1+2*K*H*m*a*a)
    dx=s*v*A*x*J
    dy=s*v*y*J
    assert min(dx,dy)>F(3,20) and 0<u<F(1,2)
    assert (1/(a*b))**2+K<4
    loss=p*(1+14*317)
    R=(1-loss)**2/(1/min(X,Y)+196*n*q*p)
    print(L,f,'ppm floors',*(r*10**6//1 for r in (X,Y,R)))
    assert R>1 and 1-loss>0
for j in range(256):
    g=(j//2)^((j//2)>>1)
    p=0
    for i in reversed(range(7)):
        p^=(g>>i)&1
        assert p==((j>>(i+1))&1)
    for i in range(7):
        p^=(g>>i)&1
    assert p==0
print('256 prefix and inverse paths')
