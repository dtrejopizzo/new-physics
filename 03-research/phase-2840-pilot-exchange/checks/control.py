from fractions import Fraction as F
from math import factorial
n,m=43000,47000
P,Q,c,L,R,x,b,h=map(F,['.060452','.060463','.03586','.8','.35','.20','.035178','1.03'])
p=P-F('.02815')**2
q=Q-F('.02812')**2
V=(P-(b*x+F('.000009'))**2)/n+p/m
U=Q/n+q/m
d=F('.0001')
base=x*x*V/(V+(b*x)**2)
diag=2*q/m*2/(m*L)*2/c**3
off=d*d/(4*c*c)
cross=2*x*d/(m*L*c**2)
def clip(sign,t):
 gap=R-sign*x
 rho=t*h/(3*n*c)
 z=t*(R-max(sign,0)*b*x/c)-t*t*U/(2*c*c*(1-rho))
 assert 0<rho<1 and z>0
 return (2*gap/(t*F('2.718'))+4/(t*F('2.718'))**2)/sum(z**j/factorial(j) for j in range(55))
loss=clip(1,74)+clip(-1,100)
low=base-diag-off-cross-loss
for name,v in zip(('base','diagonal','off diagonal','cross','clipping','risk'),(base,diag,off,cross,loss,low)):
 print(name,'trillionths floor',int(v*10**12))
assert low>F('.002035543')>F('.002028031')
assert b<c and 4*F('.00002')+F('.000018')<=d
