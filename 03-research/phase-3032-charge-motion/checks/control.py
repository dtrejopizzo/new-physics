from fractions import Fraction as F
from math import factorial
e=F(1602176634,10**28)
u=e*10**15
time=10*2*F(22,7)*e/(F(662607015,10**42)*10**12)
pi=F('3.14')
eps=F('.1')
B=F('.58')/10**6
mu=12*F('.541')
assert F('1.415')**2>2
q=1/sum((pi/2)**j/factorial(j) for j in range(14))
M=1+4*q/(1-q*q)
base=(24*64+55000*F(64,63))/100000
D=4*F('1.415')*u/(pi*pi*eps)
flat=time*F('.541')/153*u*M/(2*eps)
for h in map(F,['3','4','5']):
    recoil=2*B*(mu*mu+2*mu)*D**2*time**3/(3*h**6)
    s=1-flat-recoil
    print('height um',h,'static and dynamic loss ppm below',flat*10**6//1+1,recoil*10**6//1+1,'coherence ppm above',s*10**6//1,'ratio ppm below',base/(s*s)*10**6//1+1)
    assert s>0 and base/(s*s)<{3:F('.828044'),4:F('.702429'),5:F('.685036')}[h]
assert flat<F('.080501')
