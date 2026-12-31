from fractions import Fraction as Q
from math import factorial
def tail(x):
    x=Q(x)
    assert x>0
    return 1/sum(x**i/factorial(i) for i in range(50))
eta=Q(4,5)
eps=Q(1,22000)
R=eta**2/3
V=R*(1+4*eps+eps**2)
u=Q(3,25)
c=5*u*u/9
cut=Q(1,100)
gamma=Q(3,200)
mu=Q(817,10000)
assert mu**2>R/32
B=u*u*(mu+gamma/2)**2/(u*(1-gamma)-c*(1+gamma)*Q(21,16))+Q(11,10)*u*6*eps
amp=(1-Q(1,200))**2*(1-Q(9,800))
D=R*(1-eps)**2*amp
G=-u*(2*D-V)/16+c*Q(17,256)*V
H=u/16+c*Q(21,256)
L=Q(2,3)*eta*Q(707,1000)
assert Q(707,1000)**2<Q(1,2)
M=Q(2,3)*eta+eta*(1-eta)/3
a=Q(16,25)
attack=-u*(2*a*L-a*a*M)/16+c*(a*a/16+a**4/256)*M+Q(11,10)*u*6*eps
for label,x in [('null',88000*(u*cut-B)),('miss',88000*(-u*cut-G)-1000*(H-G)),('spoof miss',88000*(-u*cut-attack))]:
    print(label,'exponent floor',x//1)
    print('tail ceiling ppb',-(-tail(x)*10**9//1))
assert tail(10)<eps
assert u*(1-gamma)>c*(1+gamma)*Q(21,16)
assert 4*tail(88000*(u*cut-B))<Q(7,10000)
assert tail(88000*(-u*cut-G)-1000*(H-G))+tail(80)+tail(Q(25,2))+tail(Q(19,2))<Q(15,100000)
assert tail(88000*(-u*cut-attack))+tail(80)<Q(1,10**8)
