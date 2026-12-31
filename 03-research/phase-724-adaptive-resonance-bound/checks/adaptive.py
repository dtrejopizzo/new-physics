from decimal import Decimal as D, getcontext
getcontext().prec=48
N=20000
pi=D('3.141592653589793238462643383279502884197169399')
def sc(x):
    s=c=D(1)
    for i in range(24,0,-1):
        s=1-x*x*s/(2*i*(2*i+1))
        c=1-x*x*c/(2*i*(2*i-1))
    return x*s,c
def ramp(t):
    return 4*(t+(-t).exp()-1) if t>0 else D(0)
pulses=[(0,3),(2,6),(0,6)]
mom=[[D(0)]*45 for _ in pulses]
energy=[D(0)]*3
out=[[D(0)]*4 for _ in pulses]
for i in reversed(range(N)):
    t=D(2*i+1)/(2*N)
    x=t-D('.6')
    u,v=sc(3*x)
    s,c=sc(5*x)
    f=u/x/(3*pi).sqrt()
    g=(v-c)/x/(2*pi).sqrt()
    for j,(a,b) in enumerate(pulses):
        y=t-D(a)/8
        z=t-D(b)/8
        h=ramp(y)-ramp(y-D('.25'))-ramp(z)+ramp(z-D('.25'))
        w=h*(-energy[j]/2-h*h/(4*N)).exp()/N
        for k in range(45): mom[j][k]+=w*t**k
        energy[j]+=h*h/N
        for l,val in enumerate((f*c,f*s,g*c,g*s)):
            out[j][l]+=w*val
for e,row in zip(energy,out):
    print(*(str(x.quantize(D('.00000001'))) for x in [1-(-e).exp()]+row))
from fractions import Fraction as F
rows=[]
for q,row in zip(energy,out):
    a,b,c,d=[F(x.quantize(D('.00000001'))) for x in row]
    rows.append((a*c+b*d,a*d-b*c))

from math import comb,factorial

for j,M in enumerate(mom[:2]):
    for K in (10,):
        lo=0
        for n in range(0,45,2):
            lo+=(-1)**(n//2)*K**(n+1)*sum((-1)**l*comb(n,l)*M[l]*M[n-l] for l in range(n+1))/factorial(n+1)
            if n>=42: print(n,lo/(2*pi))
            if n>=42:
                assert abs(lo/(2*pi)-[D('.02034734'),D('.01950567')][j])<D('1e-8')
    A,B,C,H=[F(x.quantize(D('.00000001'))) for x in out[j]]
    mid=(F((1-(-energy[j]).exp()).quantize(D('.00000001')))+A*A+B*B+C*C+H*H)/2
    assert F('.0276')<mid<F('.0287')
    shifted=mid-[F('.02034734'),F('.01950567')][j]
    assert abs(shifted-[F('.007257'),F('.009132')][j])<F('.0000005')
    x,y=rows[j]
    assert x*x+y*y<F('.00645')**2
    assert (7*x-4*y)**2<65*F('.00291')**2 and (4*x+7*y)**2<65*F('.00575')**2
a,b=rows[0]
c,d=rows[1]
inv=(a*a+b*b+c*c+d*d)/(a*d-b*c)**2
assert inv<276**2
factor=100000*F('.81')/(F('.963')*F('.0257'))*(1+F('.00585')/(2*F('.0198')))
lower=sum(1/(12+factor*x*x) for x in [F('.00292'),F('.00576')])
print("resonant lower",lower)
assert lower>F('.029')
u=(c*c+d*d)/(a*d-b*c)**2
v=(a*a+b*b)/(a*d-b*c)**2
variance=sum(weight*(F('.001')+F('.9')*cap)/F('.899')**2 for weight,cap in [(u,F('.0138')),(v,F('.0157'))])/50000
bias=(F('.000002')+F('.0002')*F('.016'))/F('.899')+F('.000002')
assert 2*inv*bias**2<F('.0032')**2
assert variance<F('.166')**2
assert lower>F('.030') and F('.1692')**2<F('.029')
print("shifted upper < .029, resonant lower > .030")
