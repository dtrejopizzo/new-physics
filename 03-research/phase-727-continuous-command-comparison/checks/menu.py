from decimal import Decimal as D, getcontext
getcontext().prec=48
N=2400
pi=D('3.141592653589793238462643383279502884197169399')
def sc(x):
    s=c=D(1)
    for i in range(24,0,-1):
        s=1-x*x*s/(2*i*(2*i+1))
        c=1-x*x*c/(2*i*(2*i-1))
    return x*s,c
def ramp(t):
    return 4*(t+(-t).exp()-1) if t>0 else D(0)
from fractions import Fraction as Q
data=[]
for i in reversed(range(N)):
    t=D(2*i+1)/(2*N)
    x=t-D('.6')
    u,v=sc(3*x)
    s,c=sc(5*x)
    f=u/x/(3*pi).sqrt()
    g=(v-c)/x/(2*pi).sqrt()
    def pulse(a,b):
        y=t-D(a)/8
        z=t-D(b)/8
        return ramp(y)-ramp(y-D('.25'))-ramp(z)+ramp(z-D('.25'))
    data.append((pulse(0,3),pulse(2,6),(f*c,f*s,g*c,g*s)))
for j in range(65):
    E=D(0)
    row=[D(0)]*4
    for l,r,Y in data:
        c=(l*(64-j)+r*j)/64
        w=c*(-E/2-c*c/(4*N)).exp()/N
        E+=c*c/N
        for i in range(4):row[i]+=w*Y[i]
    assert E<D('.05')
    a,b,c,d,q=[Q(x.quantize(D('.00000001'))) for x in row+[1-(-E).exp()]]
    assert a*a+b*b<Q('.12')**2 and c*c+d*d<Q('.09')**2
    p=Q('.001')+Q('.45')*(q+a*a+b*b+c*c+d*d)
    X=Q('.9')*(a*c+b*d)
    Y=Q('.9')*(a*d-b*c)
    assert Q('.023')<p<Q('.027')
    J=100000*(Q('.024')**2*(7*X-4*Y)**2+Q('.008')**2*(4*X+7*Y)**2)/65
    assert J<Q('.0218')*p*(1-p)
    assert X*X+Y*Y<(Q('.225')*p)**2
    assert (X-Q('.10')*p)**2+(Y-Q('.17')*p)**2<(Q('.12')*p)**2
print('65 nodes passed')
# Uniform interpolation errors, including the residual and roundoff.
step=Q(1,64)
e=Q('.0000013')+Q('.124')*step**2/8
eq=Q('.0000013')+Q('.282')*step**2/8
assert e<Q('.000006')
cross=(Q('.38')*step+2*Q('.0000013'))**2/4
Berr=Q('.9')*((Q('.21')+e)*e+cross)
Perr=Q('.45')*(eq+2*(Q('.21')+e)*e+2*cross)
assert Berr<Q('.000011') and Perr<Q('.000016')
pmin=Q('.023')
dp=Q('.000016')
db=Q('.000011')
assert (db+Q('.225')*dp)/(pmin-dp)<Q('.001')
assert Q('.148')**2>Q('.0218')
assert 100000*Q('.024')**2*db**2<Q('.0006')**2*pmin*(1-pmin)
assert Q('.1486')**2/(1-dp/(pmin*(1-pmin)))<Q('.0222')
assert (1+Q('.121')/2+Q('.226')**2/4/(1-Q('.226')))*Q('1.007')<Q('1.085')
assert Q('.028')*Q('.226')/(1-Q('.028')*Q('1.226'))<Q('.007')
lower=2*Q('.032')-12*(Q('.024')**2+Q('.008')**2)-Q('.0222')*Q('1.085')
print('continuous menu lower', lower)
assert lower>Q('.0322')
