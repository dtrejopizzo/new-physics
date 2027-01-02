from fractions import Fraction as F
from math import comb,isqrt
q,v=F(96,625),F(2,5)
a=v*v/2
def bits(i):return bin(i).count('1')
def quantum(n):
    R=range(2**n)
    def key(i,j):return bits(i),bits(j),bits(i&j)
    pairs={key(i,j):(i,j) for i in R for j in R if bits(i)>bits(j)}
    def rho(i,j):
        d=abs(bits(i)-bits(j))
        return v**bits(i^j)*[1,v/2][d]/2**n if d<=1 else F(0)
    def deriv(i,j):return 2*(bits(i)-bits(j))*rho(i,j)
    def L(i,j,k):return int(key(i,j)==k)-int(key(j,i)==k)
    rows=[[sum(rho(i,t)*L(t,j,k)+L(i,t,k)*rho(t,j) for t in R) for k in pairs]+[2*deriv(i,j)] for i,j in pairs.values()]
    for h,row in enumerate(rows):
        c=row[h]
        row[:]=[x/c for x in row]
        for j,b in enumerate(rows):
            if h!=j:
                b[:]=[x-b[h]*y for x,y in zip(b,row)]
    return sum(deriv(i,j)*sum(row[-1]*L(i,j,k) for k,row in zip(pairs,rows)) for i in R for j in R)
def second(x):
    D=1+a*x
    return 1/D+(1-x*x)*(D-a)**2/(D*(D*D-2*a*a*(1+x)))
def two(x):return (second(x)+second(-x))/2
# interpolate cleared numerator and certify nonnegative coefficients
def den(x):
    D=1+a*x
    return D*(D*D-2*a*a*(1+x))
slope=F(849,1000)
def poly(x):return (two(F(0))-slope*x*x-two(x))*den(x)*den(-x)
def mul(p,b):return [i+b*j for i,j in zip([0]+p,p+[0])]
coef=[F(0)]*9
for i in range(9):
    p=[poly(F(i))]
    for j in range(9):
        if j!=i:p=[x/(i-j) for x in mul(p,-j)]
    coef=[x+y for x,y in zip(coef,p)]
print(coef)
assert coef[0]==0 and coef[2]+sum(min(x,0) for x in coef[3:])>=0
price=q/98
scale=q/(1+5*q)
w=[comb(5,j)*q**j*(1-q)**(5-j) for j in range(6)]
Q=[0,v**4,two(F(0))*v**4]+[quantum(n) for n in range(3,6)]
print('oracle units ppm',*[int(z/v**4*10**6)+1 for z in Q])
J=sum(x*y for x,y in zip(Q,w))
K=v**4*(w[1]*(1-a*a)+w[2]*slope)
def bound(N):
    A=(N+12)*max(price/2,scale*J/2)
    r=F(isqrt(int(10**30*A/(16+A)))+1,10**15)
    return scale*(J-K*(1-r)/2)/price
for N in [10000,100000]:
    print(N,'upper ppm',int(bound(N)*10**6)+1)
assert coef[1]==0 and quantum(1)==v**4 and quantum(2)>=Q[2]
lo,hi=10000,100000
while hi-lo>1:
    mid=(lo+hi)//2
    if bound(mid)<1:lo=mid
    else:hi=mid
assert bound(lo)<1<=bound(hi)
print('excluded through',lo)
