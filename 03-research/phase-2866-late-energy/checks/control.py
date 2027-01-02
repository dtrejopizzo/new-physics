from fractions import Fraction as F
from math import factorial,comb
from functools import lru_cache
L=F(3,2)
pi=F('3.14159265358979323846264338327950288419716939937510')
n=13
def mul(a,b):
 return [sum(a[j]*b[i-j] for j in range(len(a)) if 0<=i-j<len(b)) for i in range(len(a)+len(b)-1)]
def der(a):return [a[i]*i/L for i in range(1,len(a))]
P=[[0]*i+[1,-2,1] for i in range(2,n+2)]
def dot(a,b):return sum(F(L*x,i+1) for i,x in enumerate(mul(a,b)))
def gram(a,b):
 d,e=der(a),der(b)
 return 38*dot(a,b)+F('1.001')*dot(d,e)+F('.0000041')*dot(der(d),der(e))
H=[[gram(a,b) for b in P] for a in P]
# phase around guard center
Q=10**34
@lru_cache(None)
def coef(j):
 return [round(Q*(pi*j*L/2)**k/factorial(k)) for k in range(72)]
@lru_cache(None)
def moment(i,k):
 # integral (s-.5)^k s^i g
 return L*sum(comb(i,r)*F(1,2**(i-r))*( (1-(-1)**(r+k+1))*F(1,2**(r+k+1)*(r+k+1))-L*(F(1,2**(r+k+2))-F(1,(-6)**(r+k+2)))/(r+k+2)-F(1,4)*(F(1,2**(r+k+1))-F(1,(-6)**(r+k+1)))/(r+k+1)) for r in range(i+1))
@lru_cache(None)
def weights(i):return [round(Q*moment(i,k)) for k in range(72)]
basis=[(0,0)]+[(j,b) for j in range(1,4) for b in (0,1)]
def entry(i,j,b):
 return F(sum((-1)**(k//2)*coef(j)[k]*(weights(i)[k]-2*weights(i+1)[k]+weights(i+2)[k]) for k in range(b,72,2)),Q*Q)
M=[[entry(i,*a) for a in basis] for i in range(2,n+2)]
def solve(H,M):
 I=[a+b for a,b in zip(H,M)]
 for k in range(len(H)):
  I[k]=[F(x,I[k][k]) for x in I[k]]
  for i in range(len(H)):
   if i!=k:I[i]=[x-I[i][k]*y for x,y in zip(I[i],I[k])]
 return [x[len(H):] for x in I]
U=solve(H,M)
G=[[sum(M[k][i]*U[k][j] for k in range(n)) for j in range(7)] for i in range(7)]
Z=solve(G,[[int(i==j) for i in range(7)] for j in range(7)])
def atan(z):return sum((-1)**i*F(1,(2*i+1)*z**(2*i+1)) for i in range(45))
assert abs(16*atan(5)-4*atan(239)-pi)+F(20,5**91)<F(1,10**49)
assert F(4)**72/factorial(72)<F(1,10**60)
assert F(8)**100/factorial(100)<F(1,10**60)
assert max(abs(x) for j in range(4) for x in coef(j))<200*Q
assert max(abs(sum(U[k][j]*Z[j][i] for j in range(7))) for i in range(7) for k in range(n))<10**13
c=F('6.125')
tau=F('.002001')
assert c*c<38 and 1+c*c*tau*tau<F('1.001') and tau*tau<F('.0000041')
assert F('.000117')*(F('1.007')+F('.46')/c)/F('.999999')<F('.00013')
from math import isqrt
def point(l):
 v=[]
 for j,b in basis:
  x=j*pi/2*(F(l,100)-F('1.75'))
  v.append(F(round(Q*sum((-1)**(k//2)*x**k/factorial(k) for k in range(b,100,2))),Q))
 norm2=sum(v[i]*Z[i][j]*v[j] for i in range(7) for j in range(7))
 return F('0.00013')*(isqrt(int(norm2))+1)+F(1,10**9)
vals=[point(l) for l in range(20,101)]
assert 13*7*10**13*2*7*62*10**9<10**29
assert F(31)*F(33,7)**2/80000<F('.009')
energy=sum((max(a,b)+F('.009'))**2 for a,b in zip(vals,vals[1:]))/100
assert sum(F('9.98')**j/factorial(j) for j in range(22))>32*500
late=(F('1.000001')*(F(isqrt(int(energy*10**12))+1,10**6)+F('.002')))**2
s0=F('.014')**2/(1-F('12.25')*F('.000117')**2)
mx=s0+late/(2*c)
charge=F('.22')+(late+c*s0)/(c*c*(1-mx))
print('upper millionths command energy, late delivered energy, maximum late bright fraction, integrated full fraction',*[int(x*10**6)+1 for x in (energy,late,mx,charge)])
assert mx<1 and charge<F('.31')
