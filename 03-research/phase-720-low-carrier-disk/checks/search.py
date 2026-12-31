from math import sin,cos,exp,sqrt,pi
from itertools import combinations
N=200
ts=[(i+.5)/N for i in range(N)]
def ramp(t):
    return 4*(t+exp(-t)-1) if t>0 else 0
def pulse(a,b):
    c=[ramp(t-a)-ramp(t-a-.25)-ramp(t-b)+ramp(t-b-.25) for t in ts]
    e=0
    w=[]
    for x in reversed(c):
        w.append(x*exp(-e/2)/N)
        e+=x*x/N
    return w[::-1],1-exp(-e)
P={(i/8,j/8):pulse(i/8,j/8) for i in range(5) for j in range(i+2,7)}
best=(100,)
for B in range(3,11):
 for A in range(1,B):
  for k in range(11):
   y=k/10
   for odd in [0,1]:
    F=[];G=[]
    for t in ts:
        x=t-y
        z=complex(cos(B*x),sin(B*x))
        F.append(z*sin(A*x)/x/sqrt(A*pi))
        G.append(z*((cos(A*x)-cos(B*x)) if odd else (sin(B*x)-sin(A*x)))/x/sqrt((B-A)*pi))
    rows=[]
    for key,(w,q) in P.items():
        f=sum(x*u for x,u in zip(w,F));g=sum(x*u for x,u in zip(w,G))
        r=f*g.conjugate()
        rows.append((r.real,-r.imag,q/2+(abs(f)+abs(g))**2/2,key))
    for (a,b,p,u),(c,d,q,v) in combinations(rows,2):
        R=(p*(c*c+d*d)+q*(a*a+b*b))/(50000*((a*d-b*c)**2+1e-30))
        if R<best[0]:best=(R,A,B,k,odd,u,v,a,b,c,d,p,q)
print(best[:7],*[round(x,5) for x in best[7:]])
