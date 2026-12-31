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
    if len(rows)<=2:
        assert 1-(-q).exp()<D('.0432')
        assert a*a+b*b<F(101,1000)**2 and c*c+d*d<F(71,1000)**2
assert (1-(-energy[2]).exp()).quantize(D('.00000001'))==D('.10497158')
(a,b),(c,d)=rows[:2]
inv=(a*a+b*b+c*c+d*d)/(a*d-b*c)**2
print("inverse Frobenius square ceiling", -(-inv.numerator//inv.denominator))
noise=inv*F(70,1000)/22500
slope=F(56,1000)/5000/F(52,1000)**2
print("noise, slope variance upper",*(str(D(x.numerator)/x.denominator)[:10] for x in (noise,slope)))
assert inv<300**2 and noise<F(49,100)**2 and slope<F(65,1000)**2
assert ((F(49,100)+F(66,1000)+F(1,1000))/F(9,10))**2<F(39,100)
