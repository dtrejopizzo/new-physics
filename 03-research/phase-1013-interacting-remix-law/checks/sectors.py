from fractions import Fraction as F
eta=F(4,5)
# (5/4)^2 (x+L/5)^2 - x(x+L) = (3x-L)^2/16
assert F(25,16)-1==F(9,16) and F(25,16)*F(2,5)-1==-F(6,16)
assert 2/(1+F(1,5))**2<F(6,5)**2
assert 1-eta*F(6,5)>=F(1,10)*F(1,4)
g=F(9,10000)
f=16*g*g
K=min(f/2,4*(f/8)**6/(100*eta**10))
assert K>0 and 8*K<1
print("risk decrement coefficient at least 10^-",len(str(K.denominator))-len(str(K.numerator))+1)
def norm(p):
    return sum(F(2*x*y,i+j+1) for i,x in enumerate(p)
               for j,y in enumerate(p) if (i+j)%2==0)
def moment(p):
    return norm([i*x for i,x in enumerate(p) if i])/norm(p)
m=[moment(p) for p in ([1,0,-1],[0,1,0,-1])]
assert m==[F(5,2),F(21,2)]
p,q=[eta*F(49,100)*(1-z/25)/2 for z in m]
N=100000
A,B,C=F(76,10000),F(94,10000),F(316,10000)
assert N*p*A*A>=1 and N*q*B*B>=1 and N*p*q*C*C>=2
assert 2*N*(q/10)**2>25
risk=(C+2*(A+B+A*B))/F(81,100)+F(4,2**25)
assert risk<F(82,1000)
print("singles floors",p,q,"connected slope floor",p*q,"absolute risk upper",risk)
