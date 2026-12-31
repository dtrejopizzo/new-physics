from fractions import Fraction as F
from math import factorial
n=50000
p=F(325,10000)+F(17,9000)
pos=F(99,100)**2*F(7071,10000)*(1-F(1,100)-F(1,80))
neg=F(99,100)**2*F(7072,10000)/5
r=F(1,100)
delta=r*r
def expneg(y):
    assert y>0
    return 1/sum(y**i/factorial(i) for i in range(120))
for ay,an,qy,qn in [(40,1,125,12),(39,2,120,16),(39,1,130,8),(38,3,115,20)]:
    A,B,Q,R=[F(t,1000) for t in (ay,an,qy,qn)]
    L=1-F(3,8)*(A+B)
    def cost(D,q):
        a=L+D
        c=a-2*D/q
        assert 0<c<a
        return [1/a,(1-q/2)/a+q/(2*c),(1-q)/a+q/c]
    Y,N=cost(A,Q),cost(B,R)
    def mix(a,b,t):
        return a+t*max(0,b-a)
    w=(mix(Y[0],N[2],r)+mix(N[0],Y[2],delta))/2
    l=mix(N[1],Y[1],r)
    assert w<l
    def m(y):
        return (w+l+(w-l)*y)/2
    a,b,c=m(pos),m(0),m(-neg)
    assert 0<a<b<c and c*a<=b*b
    base=a*(1+p*((b/a)**2-1))
    demand=R+(Q-R)*F(10707667,25000000)
    h=F(12,100)
    y=n*(1-base)
    z=3350*(h-h*h/2)-n*demand*h
    print(ay,an,qy,qn,1+int(n*demand),int(y),int(z))
    if min(y,z)>0:
        print('ppb',1+int(10**9*(10**9*expneg(y)+expneg(z))))
    iid=n*(1-(81*w+19*l)/100)
    if iid>0:
        print('iid ppb',1+int(10**9*(10**9*expneg(iid)+expneg(z))))
from math import comb
k=3350
null=alt=0
for j in range(k+1):
    u=comb(k,j)*7**(k-j)
    v=comb(k,j)*19**j*181**(k-j)
    if (null+u)*10**9>8**k:
        power=(alt+v*F(8**k-10**9*null,10**9*u))/200**k
        print('boundary and power upper in millionths',j,1+int(power*10**6))
        break
    null+=u
    alt+=v
