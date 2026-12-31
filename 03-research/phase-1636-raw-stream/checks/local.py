from fractions import Fraction as F
n=25000
eps=16*n*(F(1,9*94**9)+F(1,2**80))
def up(x):
    return -(-10**9*x//1)
def down(x):
    return 10**9*x//1
print("global flag probability upper x1e18",-(-10**18*eps//1))
for t in [F(8,10),F(9,10),F(95,100),F(98,100)]:
    u=F(1920,n)/t**8+eps*(F(182)/t**8+4)**2
    for k in (8,108,10008):
        gap=F(1,5*k+4)
        p=n*((15-gap)*t**8+27*eps)/128
        lo=225/p
        print(t,k,up(u),down(lo),down(lo-u))
# rational two-orbital Slater projection and number variance
P=[[F(i*j,25) for j in (3,4)] for i in (3,4)]
u=[F(1),F(-1)]
mean=sum(P[i][i]*u[i] for i in range(2))
variance=sum(P[i][i]*u[i]**2 for i in range(2))-sum(P[i][j]**2*u[i]*u[j] for i in range(2) for j in range(2))
assert variance==1-mean**2
for x,z in [(3,4),(5,12),(7,24)]:
    assert (x*x-z*z)**2+4*(x*z)**2==(x*x+z*z)**2
print("variance and column identities OK")
