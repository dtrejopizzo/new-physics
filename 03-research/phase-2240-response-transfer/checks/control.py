from fractions import Fraction as F
c=F(97,200)
n=144
# coefficients of E[prod(1+t X)(1+u X)] with one factor pair per site
def moments(start):
    D={(start,0,0):1}
    for _ in range(n):
        R={}
        for (b,i,j),v in D.items():
            for z,T in enumerate(((8999,1),(9,8991))[b]):
                for h,k,w in ((0,0,400),(1,0,97*z),(0,1,97*z),(1,1,97)):
                    if i+h<=2 and j+k<=2:
                        key=z,i+h,j+k
                        R[key]=R.get(key,0)+v*T*w
        D=R
    def E(i,j):
        return F(sum(D[z,i,j] for z in (0,1)),(9000*400)**n)
    assert E(0,0)==1 and E(2,0)==E(0,2)
    return E(2,0),E(2,2)
M,Q=moments(1)
_,R=moments(0)
p=F(1,10)
J=86400*(p*c*5*M)**2/(c/2*(p*63*Q+(1-p)*169*R))
from math import comb
d=F(1,10**36)+F(1,4)**64
e=384000*d/(1-d)
assert e<F(4,10**31)
assert 2**64<16*comb(64,32)
pi=F(22,7)
u=F(2,25)
assert 4*(pi*u)**32*10**18<29 and 65/u<29**2
assert 4*32*pi*(pi*u)**31*10**18<400*29
assert 400*29+F(29**3,2)+2*pi*65*29<36000
assert sum(F(1,4)**i/F([1,1,2,6][i]) for i in range(4))>F(5,4)
# Reference Jacobian in row order flag, X, adjacent XX, Y
tau=F(899,900)
b=p*p+p*(1-p)*tau
det=F(1,2)*c/2*(c/2)**2*p*(1-p)*p*c/2
assert det>F(1,10**6)
assert 24*10**6*4*F(1,10**23)<F(1,2)
assert 2*24*10**6*F(1,10**23)<F(1,10**15)
B=86400*23*144*143//2
assert B<3*10**10
D=c*5*p*M
V=c/2*(p*63*Q+(1-p)*169*R)
assert 86400*D>1 and 86400*V>1
# normalized test
v=86400*V/B**2
s=86400*D/B
lower=(s-F(1,10**20))**2/(v+F(1,10**14))
print('normalized slope and second moment floors times 1e15',int(s*10**15),int(v*10**15))
print('transfer TV ceiling times 1e33',int(e*10**33)+1)
print('efficient information floor in thousandths',int(lower*1000))
assert lower>2500
