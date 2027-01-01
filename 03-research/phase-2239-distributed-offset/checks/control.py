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
print('information floor in thousandths',int(1000*J))
S=10**36
def up(x):return -(-x.numerator//x.denominator)
def mul(A,B):
    return tuple(tuple((sum(A[i][k]*B[k][j] for k in range(2))+S-1)//S for j in range(2)) for i in range(2))
def power(A,n):
    if n==0:return ((S,0),(0,S))
    B=power(A,n//2)
    C=mul(B,B)
    return mul(C,A) if n%2 else C
def step(x,y):
    return ((up(S*x*8999/9000),up(S*y/9000)),(up(S*x/1000),up(S*y*999/1000)))
T=step(F(1),F(1))
def risk(n,s,t):
    d=c*t*t/(4*(1-t/3))
    W=step(1+d,1+d-t*c*s/2)
    A=power(mul(power(W,n),power(T,996-n)),100)
    return F(9*sum(A[0])+sum(A[1]),10*S)
for n,s in [(432,F(1,2)),(96,F(866,1000)),(432,F(707,1000)),(96,F(707,1000))]:
    print(n,s,min((up(10**6*risk(n,s,F(i,1000))),i) for i in range(1,90)))
def joint(s,u,t,v):
    def block(n,h,w):
        d=c*w*w/(4*(1-w/3))
        return power(step(1+d,1+d-w*c*h/2),n)
    A=power(mul(mul(mul(block(432,s,t),power(T,456)),block(96,u,v)),power(T,12)),100)
    return F(9*sum(A[0])+sum(A[1]),10*S)
def sine(i):
    x=F(314159*i,180*100000)
    return x-x**3/6+x**5/120-x**7/5040
def bound(degrees):
    total=0
    for i in range(0,degrees,5):
        s,u=sine(i),sine(degrees-i-5)
        best=min(joint(s,u,F(t,1000),F(v,1000)) for t in (range(0,26,5) if s else [0]) for v in (range(0,51,5) if u else [0]))
        total+=best
    return up(total*2*10**6)
for deg in (90,85,80,75,60):
    print(deg,bound(deg))
def signals(s,t):
    d=c*t*t/(4*(1-t/3))
    W=power(step(1+d,1+d-t*c*s/2),432)
    A=power(mul(mul(mul(W,power(T,12)),W),power(T,120)),100)
    return F(9*sum(A[0])+sum(A[1]),10*S)
for deg in range(35,81,5):
    a,i=min((up(10**6*signals(sine(90-deg),F(i,1000))),i) for i in range(1,30))
    b,j=min((up(10**6*risk(96,sine(deg),F(j,1000))),j) for j in range(1,60))
    print(deg,a,i,b,j,a+2*b)
assert 64+100*(432*2+96+36)+336==100000
assert J>2500
assert signals(sine(25),F(12,1000))<=F(17080,10**6)
assert risk(96,sine(65),F(32,1000))<=F(53671,10**6)
assert risk(96,sine(60),F(32,1000))<=F(59901,10**6)
print('worst failure ppm shared, differential up to five degrees',17080+2*53671,17080+2*59901)
n=216
M,Q=moments(1)
_,R=moments(0)
print('alternative 216 floor in thousandths',int(1000*86400*(p*c*5*M)**2/(c/2*(p*63*Q+(1-p)*169*R))))
dark=F(9,10)*F(8999,9000)**9500*(p*F(899,900)**901+1-p)**99
print('antipodal floor in millionths',int(dark*500000))
