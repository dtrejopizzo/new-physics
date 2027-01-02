from fractions import Fraction as F
from math import factorial as fac,comb
S=10**22
p=F('3.1415926535897932384626433832795028841971')
def coefficients(j):
    t=[F(int(10**35*(-1)**k*(p*j/2)**(2*k)/fac(2*k)),10**35) for k in range(85)]
    m=[sum(a*F(2,2*k+i+1) for k,a in enumerate(t)) if i%2==0 else 0 for i in range(71)]
    m=[F(int(x*10**30),10**30) for x in m]
    return [int(S*p**n/fac(n)*sum(comb(n,i)*F(21,20)**(n-i)*m[i] for i in range(n+1))) for n in range(71)]
u,v,w=map(coefficients,(1,3,9))
co=[[F(7*x+24*y,25) for x,y in zip(u,w)],v]
from math import isqrt
Q=10**15
def inner(a,b):
 return sum(x*y*(-1)**((i-j)//2)/(i+j+1) for i,x in enumerate(a) for j,y in enumerate(b) if (i+j)%2==0)/S**2
G=[inner(co[i],co[j]) for i,j in [(0,0),(1,1),(0,1)]]
der=[[2*j*x for j,x in enumerate(a) if j] for a in co]
print('trace and derivative ceilings',*[int(sum(inner(a,a) for a in l)*1000)+1 for l in [co,der]])
print('gram',*[int(x*10000) for x in G])
c=F(49,8)
pairs=[(0,0),(1,1),(0,1)]
def metric(h,N):
 L=1+2*h
 inv=lambda j:1/(c*c+(p*j/L)**2)
 B=[x*inv(N+1) for x in G]
 for j in range(1,N+1):
  t=p*j/(2*L)
  trig=[int(S*t**r/fac(r)) if (r+j)%2 else 0 for r in range(110)]
  assert t**110/fac(110)<F(1,10**40)
  v=[inner(x,trig) for x in co]
  for k,(a,b) in enumerate(pairs):
   B[k]+=2/L*(inv(j)-inv(N+1))*v[a]*v[b]
 pad=F(1,10**12)
 a,b,d=B
 return F(isqrt(int(((a+pad)*(b+pad)-max(0,abs(d)-pad)**2)*10**28))+1,10**14)
eta=F('.8')
def cost(t,eff=eta):
 return 1/((1-t)*(2-eff+eff*t))
def price(gamma):
 a=eta-gamma
 return max(a*a*cost(F('.35')*a),gamma**2*cost(F('.64')+F('.35')*gamma))
P,slope=min((price(F(i,10000)),i) for i in range(2800,3401))
print('slope ten-thousandths, price upper billionths',slope,int(P*10**9)+1)
h=F('.01')
M=metric(h,8)
for e in map(F,['1.6','1.7','1.75','1.8','1.85','2']):
 W=F('1.000001')*F(isqrt(int(e*10**16))+1,10**8)+F('.000117')/h
 g=F('.000365')
 r=F('.895')*F('3.5')*W/c
 contrast=F('9.8')*M*W**2+4*F('.00001776')*r*r+2*g*r+g*g
 risk=1/(100000*P*contrast+(F(22,7)/F('.35'))**2)
 print(e,int(contrast*10**9)+1,int(risk*10**9))
 if e==F("1.8"):assert risk>F(".00204422")
for i in range(1,21):
 for j in range(20):
  eff,t=F(i,20),F(j,20)
  click=eff*(1-t)/2
  assert (eff/2)**2/(click*(1-click))==eff*cost(t,eff)
  a=1-(1-t*t)*cost(t,eff)
  assert 0<=a<=(1-eff)/(2-eff)
print('Bernoulli checks',400)
