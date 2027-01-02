from fractions import Fraction as F
from math import factorial as fac,comb
S=10**22
p=F('3.1415926535897932384626433832795028841971')
def coefficients(j):
    t=[F(int(10**35*(-1)**k*(p*j/2)**(2*k)/fac(2*k)),10**35) for k in range(85)]
    m=[sum(a*F(2,2*k+i+1) for k,a in enumerate(t)) if i%2==0 else 0 for i in range(71)]
    m=[F(int(x*10**30),10**30) for x in m]
    return [int(S*p**n/fac(n)*sum(comb(n,i)*F(21,20)**(n-i)*m[i] for i in range(n+1))) for n in range(71)]
def df(n):
    return 1 if n<2 else n*df(n-2)
def overlap(n,c):
    return sum(F(c[k]*fac(k)*(-1)**((k-n)//2),S*df(k-n)*df(k+n+1)) for k in range(n,71,2))
def G(i,j):return F(int(i==j),2*i+1)
def A(i,j):
    if (i-j)%2==0:return G(i,j)/2
    return F([0,-1,0,1][(i-j)%4],i*(i+1)-j*(j+1))/p

u,v,w=map(coefficients,(1,3,9))
co=[[F(7*x+24*y,25) for x,y in zip(u,w)],v]
omega=F("11.8")
n=64
def D(i):return 4*(2*i+3)
def H0(i,j):
    g=sum(G(i+u,j+v) for u in (0,2) for v in (0,2))
    d=D(i) if i==j else 0
    return F(4,5)*((F(245,16)**2+omega**2)*g-4*omega*int(abs(i-j)==1)+d)/(F(147,8)*F(49,4))
K=6*n
v,w=[[overlap(i,z)+overlap(i+2,z) if i<=70 else F(0) for i in range(K)] for z in co]
def M0(i,j):
    sea=sum(A(i+u,j+t) for u in (0,2) for t in (0,2))
    return F(16,25)*(sea+(v[i]*v[j]+w[i]*w[j])/2)
I=range(n)
L=[[H0(i,j)-F(1,5)*int(i==j>=n-2) for j in I] for i in I]
M=[[M0(i,j) for j in I] for i in I]
def check(c):
 R=10**14
 mat=[[int(R*(c*L[i][j]-M[i][j]))-100*int(i==j) for j in I] for i in I]
 for i in I:
  pvt=mat[i][i]
  if pvt<=0:return False
  for j in range(i+1,n):
   for k in range(i+1,n):
    mat[j][k]-=mat[j][i]*mat[i][k]//pvt+n*int(j==k)
 return True
assert check(F('.35'))
assert sum(H0(i,j)**2 for i in (62,63) for j in (64,65))<F('.2')**2
tail=F('.0022')*D(64)-F('.2')
k=F('1.00381')
cap=F('.35')+F('.64')*4/(129*tail)
assert k*cap<F('.375')
print('repaired occupation millionths upper',int(k*cap*10**6)+1)
from math import isqrt
g=F('.03396')
assert (g-3*k*F('.000000949'))**2>g*k*F('.033732052')/(1-F('.6')*(k-1))
def root(z):
 return F(isqrt(int(z*10**12))+1,10**6)
def bound(a,b,c,d,l,r):
 # occupations [a,b],[c,d], normalized determinant [l,r]
 q=max(u+v-2*u*v for u in (a,b) for v in (c,d))
 e=q*g*r/4
 vac=(1-b)*(1-d)
 even=g*(b/(1-b)+d/(1-d))/(1-e/vac)
 if a*c: even+=min(1,g*((1-a)/a+(1-c)/c)/(1-e/(a*c))) if a*c>e else 1
 else: even+=1
 if e*even<limit:return True
 B=c*(1-d)
 if not B:return False
 # Q^2-4AB=(a-b)^2 for exact occupations
 y=root(g/B)
 if c>b:y=min(y,root(g*(1-l)/B)*q/(c-b))
 loss=1 if c<=b else min(1,(1-l)*q*q/(c-b)**2)
 vnum=min(g*(b/(1-b)+d/(1-d)),2*g*loss*(b/(1-b)+d/(1-d)))
 for j in range(20):
  s=F(j,20)
  if a*c and s*s>g*min(1,2*loss)*((1-a)/a+(1-c)/c):continue
  E=min(e,b*d*(1-s))
  if not E:continue
  upper=s+F(1,20)
  pos=upper
  if a*c>E:pos=min(pos,upper**2/(1-E/(a*c)))
  odd=(1-d)*max(0,s-y)**2
  if E*(pos+vnum/(1-E/vac)-odd)>=limit:return False
 return True
limit=F('.00175')
count=0
def visit(a,b,c,d,l,r,depth):
 global count
 if a>d:return
 count+=1
 if bound(a,b,c,d,l,r):return
 assert depth<30,(a,b,c,d,l,r)
 i=max(range(3),key=lambda i:((b-a)*8,d-c,(r-l)/3)[i])
 args=[a,b,c,d,l,r]
 for k in (0,1):
  child=args[:]
  child[2*i+k]=(args[2*i]+args[2*i+1])/2
  visit(*child,depth+1)
visit(F(0),F('.375'),F(0),F('.375'),F(0),F(1),0)
print('boxes',count,'ceiling',g+limit+F('.000189'))
assert k*cap+2*F('.000012427')<F('.375')
assert F('.0319524')>F('.89')*(g+limit+F('.000189'))
a,b,u,e=map(F,['.005','.35','.0025','.000875'])
assert (F('.8')-a-u)*(F('.8')-b)>e and (a-u)*b==e
q=a+b-2*a*b
base=u*u/(a*(1-a))+4*e/q
actual=4*e/(q+2*e)
for p,s,sign in [(a*b,b*u,-1),((1-a)*(1-b),-(1-b)*u,-1),
                 (a*(1-b),(1-b)*u,1),((1-a)*b,-b*u,1)]:
 actual+=s*s/(p+sign*e)
assert base<g and actual>base
print('comparison',base,actual)
