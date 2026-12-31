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
mom=[[D(0)]*15 for _ in pulses]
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
        for k in range(15): mom[j][k]+=w*t**k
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
for M in mom[:2]:
    for K in (7,8,9,10):
        lo=0
        for n in range(0,15,2):
            lo+=(-1)**(n//2)*K**(n+1)*sum((-1)**l*comb(n,l)*M[l]*M[n-l] for l in range(n+1))/factorial(n+1)
        print(K,lo/(2*pi))
    assert lo/(2*pi)>D('.01945')
(a,b),(c,d)=rows[:2]
inv=(a*a+b*b+c*c+d*d)/(a*d-b*c)**2
assert 75940<inv<75950
for j in range(2):
    A,B,C,Dd=[F(x.quantize(D('.00000001'))) for x in out[j]]
    mid=F((1-(-energy[j]).exp()).quantize(D('.00000001')))/2+(A*A+B*B+C*C+Dd*Dd)/2
    assert F(276,10000)<mid<F(289,10000)
    assert sum(x*x for x in rows[j])<F(65,10000)**2
assert 2*(F(29,1000)-F(194,10000)+F(1,1000))+F(66,10000)<F(28,1000)
m=F(95,100)
assert inv*F(28,1000)/25000<F(292,1000)**2
upper=((F(292,1000)+F(51,1000))/m)**2
low=inv*F(55,1000)/25000/m**2
high=inv*F(60,1000)/25000/m**2
lower=low-(3*high**2+(4*300/100000/m)**2*high)/4-F(2,1000)
print("upper below .131, lower above .15")
assert upper<F(131,1000) and lower>F(15,100)
